from datetime import datetime, timedelta, timezone


def get_auth_headers(client, email, password, role="user"):
    client.post(
        "/api/auth/register",
        json={"email": email, "password": password, "role": role},
    )
    res = client.post(
        "/api/auth/login",
        json={"email": email, "password": password},
    )
    token = res.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def create_sample_event(client, admin_headers, code="BK-001", days_offset=5, seats=10, price=500.0):
    dt = (datetime.now(timezone.utc) + timedelta(days=days_offset)).isoformat()
    res = client.post(
        "/api/events",
        headers=admin_headers,
        json={
            "event_code": code,
            "name": "Sample Concert",
            "venue": "Main Arena",
            "category": "concert",
            "date_time": dt,
            "ticket_price": price,
            "seats_available": seats,
        },
    )
    return res.json()


def test_book_tickets_success_and_deducts_seats(client):
    admin = get_auth_headers(client, "admin@test.com", "admin123", role="admin")
    user = get_auth_headers(client, "user@test.com", "user123", role="user")
    event = create_sample_event(client, admin, seats=10, price=500.0)

    res = client.post(f"/api/events/{event['id']}/book", headers=user, json={"tickets": 3})
    assert res.status_code == 201
    booking = res.json()
    assert booking["tickets"] == 3
    assert booking["total_price"] == 1500.0
    assert booking["status"] == "confirmed"

    # Verify seats decreased from 10 to 7
    events = client.get("/api/events", headers=user).json()
    assert events[0]["seats_available"] == 7


def test_book_more_than_available_or_invalid_count_rejected(client):
    admin = get_auth_headers(client, "admin@test.com", "admin123", role="admin")
    user = get_auth_headers(client, "user@test.com", "user123", role="user")
    event = create_sample_event(client, admin, seats=5)

    # Exceeds seats
    res_over = client.post(f"/api/events/{event['id']}/book", headers=user, json={"tickets": 6})
    assert res_over.status_code == 400

    # Zero tickets
    res_zero = client.post(f"/api/events/{event['id']}/book", headers=user, json={"tickets": 0})
    assert res_zero.status_code == 422

    # Verify seats did not change
    events = client.get("/api/events", headers=user).json()
    assert events[0]["seats_available"] == 5


def test_cannot_book_past_event(client):
    admin = get_auth_headers(client, "admin@test.com", "admin123", role="admin")
    user = get_auth_headers(client, "user@test.com", "user123", role="user")
    past_event = create_sample_event(client, admin, code="PAST-01", days_offset=-2, seats=10)

    res = client.post(f"/api/events/{past_event['id']}/book", headers=user, json={"tickets": 1})
    assert res.status_code == 400
    assert "past" in res.json()["detail"].lower() or "started" in res.json()["detail"].lower()


def test_admin_can_add_seats_regular_user_cannot(client):
    admin = get_auth_headers(client, "admin@test.com", "admin123", role="admin")
    user = get_auth_headers(client, "user@test.com", "user123", role="user")
    event = create_sample_event(client, admin, seats=10)

    res_user = client.post(f"/api/events/{event['id']}/add-seats", headers=user, json={"seats": 20})
    assert res_user.status_code == 403

    res_admin = client.post(f"/api/events/{event['id']}/add-seats", headers=admin, json={"seats": 20})
    assert res_admin.status_code == 200
    assert res_admin.json()["seats_available"] == 30


def test_view_my_bookings_only_shows_own(client):
    admin = get_auth_headers(client, "admin@test.com", "admin123", role="admin")
    user1 = get_auth_headers(client, "u1@test.com", "pass123", role="user")
    user2 = get_auth_headers(client, "u2@test.com", "pass123", role="user")
    event = create_sample_event(client, admin, seats=20)

    client.post(f"/api/events/{event['id']}/book", headers=user1, json={"tickets": 2})
    client.post(f"/api/events/{event['id']}/book", headers=user2, json={"tickets": 4})

    res = client.get("/api/bookings/me", headers=user1)
    assert res.status_code == 200
    bookings = res.json()
    assert len(bookings) == 1
    assert bookings[0]["tickets"] == 2


def test_cancel_booking_returns_seats_and_blocks_double_cancel_or_other_user(client):
    admin = get_auth_headers(client, "admin@test.com", "admin123", role="admin")
    user1 = get_auth_headers(client, "u1@test.com", "pass123", role="user")
    user2 = get_auth_headers(client, "u2@test.com", "pass123", role="user")
    event = create_sample_event(client, admin, seats=10)

    booking = client.post(f"/api/events/{event['id']}/book", headers=user1, json={"tickets": 4}).json()

    # Another user cannot cancel it
    res_other = client.post(f"/api/bookings/{booking['id']}/cancel", headers=user2)
    assert res_other.status_code == 403

    # Owner cancels it
    res_cancel = client.post(f"/api/bookings/{booking['id']}/cancel", headers=user1)
    assert res_cancel.status_code == 200
    assert res_cancel.json()["status"] == "cancelled"

    # Seats returned to 10
    events = client.get("/api/events", headers=user1).json()
    assert events[0]["seats_available"] == 10

    # Cannot cancel twice
    res_twice = client.post(f"/api/bookings/{booking['id']}/cancel", headers=user1)
    assert res_twice.status_code == 400