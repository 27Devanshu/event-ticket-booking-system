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


def future_iso(days=5):
    return (datetime.now(timezone.utc) + timedelta(days=days)).isoformat()


def past_iso(days=5):
    return (datetime.now(timezone.utc) - timedelta(days=days)).isoformat()


def test_admin_can_create_event(client):
    headers = get_auth_headers(client, "admin@test.com", "admin123", role="admin")
    response = client.post(
        "/api/events",
        headers=headers,
        json={
            "event_code": "CON-001",
            "name": "Coldplay Live",
            "venue": "DY Patil Stadium",
            "category": "concert",
            "date_time": future_iso(10),
            "ticket_price": 4500.0,
            "seats_available": 100,
        },
    )
    assert response.status_code == 201
    data = response.json()
    assert data["event_code"] == "CON-001"
    assert data["seats_available"] == 100


def test_regular_user_cannot_create_event(client):
    headers = get_auth_headers(client, "user@test.com", "user123", role="user")
    response = client.post(
        "/api/events",
        headers=headers,
        json={
            "event_code": "CON-002",
            "name": "Unauthorized Event",
            "venue": "Hall A",
            "category": "conference",
            "date_time": future_iso(5),
            "ticket_price": 500.0,
            "seats_available": 50,
        },
    )
    assert response.status_code == 403


def test_duplicate_event_code_rejected(client):
    headers = get_auth_headers(client, "admin@test.com", "admin123", role="admin")
    payload = {
        "event_code": "DUP-001",
        "name": "Event One",
        "venue": "Venue A",
        "category": "sports",
        "date_time": future_iso(5),
        "ticket_price": 1000.0,
        "seats_available": 50,
    }
    client.post("/api/events", headers=headers, json=payload)
    response = client.post("/api/events", headers=headers, json=payload)
    assert response.status_code == 400
    assert "event code" in response.json()["detail"].lower()


def test_list_upcoming_events_excludes_past(client):
    admin_headers = get_auth_headers(client, "admin@test.com", "admin123", role="admin")
    user_headers = get_auth_headers(client, "user@test.com", "user123", role="user")

    client.post(
        "/api/events",
        headers=admin_headers,
        json={
            "event_code": "FUT-001",
            "name": "Future Show",
            "venue": "Arena",
            "category": "theatre",
            "date_time": future_iso(7),
            "ticket_price": 800.0,
            "seats_available": 40,
        },
    )
    client.post(
        "/api/events",
        headers=admin_headers,
        json={
            "event_code": "PST-001",
            "name": "Past Show",
            "venue": "Arena",
            "category": "theatre",
            "date_time": past_iso(2),
            "ticket_price": 800.0,
            "seats_available": 40,
        },
    )

    response = client.get("/api/events", headers=user_headers)
    assert response.status_code == 200
    events = response.json()
    assert len(events) == 1
    assert events[0]["event_code"] == "FUT-001"


def test_search_events_by_filters(client):
    admin_headers = get_auth_headers(client, "admin@test.com", "admin123", role="admin")
    user_headers = get_auth_headers(client, "user@test.com", "user123", role="user")

    client.post(
        "/api/events",
        headers=admin_headers,
        json={
            "event_code": "TECH-01",
            "name": "PyCon India",
            "venue": "Bengaluru",
            "category": "conference",
            "date_time": future_iso(10),
            "ticket_price": 1500.0,
            "seats_available": 200,
        },
    )
    client.post(
        "/api/events",
        headers=admin_headers,
        json={
            "event_code": "MUS-01",
            "name": "Arijit Singh Live",
            "venue": "Ahmedabad",
            "category": "concert",
            "date_time": future_iso(15),
            "ticket_price": 3000.0,
            "seats_available": 500,
        },
    )

    res = client.get(
        "/api/events/search?category=concert&max_price=3500",
        headers=user_headers,
    )
    assert res.status_code == 200
    data = res.json()
    assert len(data) == 1
    assert data[0]["event_code"] == "MUS-01"


def test_admin_update_and_delete_event(client):
    admin_headers = get_auth_headers(client, "admin@test.com", "admin123", role="admin")
    create_res = client.post(
        "/api/events",
        headers=admin_headers,
        json={
            "event_code": "UPD-01",
            "name": "Old Name",
            "venue": "Old Venue",
            "category": "sports",
            "date_time": future_iso(8),
            "ticket_price": 500.0,
            "seats_available": 30,
        },
    )
    event_id = create_res.json()["id"]

    # Update
    upd_res = client.put(
        f"/api/events/{event_id}",
        headers=admin_headers,
        json={"name": "New Name", "ticket_price": 750.0},
    )
    assert upd_res.status_code == 200
    assert upd_res.json()["name"] == "New Name"
    assert upd_res.json()["ticket_price"] == 750.0

    # Delete
    del_res = client.delete(f"/api/events/{event_id}", headers=admin_headers)
    assert del_res.status_code == 200