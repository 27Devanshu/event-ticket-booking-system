import { useEffect, useState } from "react";
import api from "../api";

export default function MyBookings() {
  const [bookings, setBookings] = useState([]);
  const [msg, setMsg] = useState("");

  const fetchBookings = async () => {
    try {
      const res = await api.get("/bookings/me");
      setBookings(res.data);
    } catch {
      setMsg("Failed to load bookings.");
    }
  };

  useEffect(() => {
    fetchBookings();
  }, []);

  const handleCancel = async (bookingId) => {
    setMsg("");
    try {
      await api.post(`/bookings/${bookingId}/cancel`);
      setMsg("Booking cancelled and seats returned.");
      fetchBookings();
    } catch (err) {
      setMsg(err.response?.data?.detail || "Could not cancel booking.");
    }
  };

  return (
    <div className="max-w-4xl mx-auto px-4 py-8">
      <h1 className="text-3xl font-bold text-gray-900 mb-6">My Bookings</h1>

      {msg && (
        <div className="mb-4 p-3 rounded-lg bg-indigo-50 text-indigo-800 text-sm">
          {msg}
        </div>
      )}

      {bookings.length === 0 ? (
        <p className="text-gray-500 text-center py-12">You have not booked any tickets yet.</p>
      ) : (
        <div className="space-y-4">
          {bookings.map((b) => {
            const eventStarted = b.event && new Date(b.event.date_time + "Z") <= new Date();
            const canCancel = b.status === "confirmed" && !eventStarted;

            return (
              <div
                key={b.id}
                className="bg-white p-5 rounded-xl shadow-sm border border-gray-100 flex flex-col sm:flex-row sm:items-center justify-between gap-4"
              >
                <div>
                  <div className="flex items-center gap-2 mb-1">
                    <h3 className="text-lg font-bold text-gray-900">
                      {b.event ? b.event.name : `Event #${b.event_id}`}
                    </h3>
                    <span
                      className={`text-xs font-semibold px-2.5 py-0.5 rounded-full ${
                        b.status === "confirmed"
                          ? "bg-green-100 text-green-700"
                          : "bg-red-100 text-red-700"
                      }`}
                    >
                      {b.status}
                    </span>
                  </div>
                  <p className="text-sm text-gray-600">
                    Tickets: <strong>{b.tickets}</strong> • Total: <strong>₹{b.total_price}</strong>
                  </p>
                  {b.event && (
                    <p className="text-xs text-gray-500 mt-1">
                      📍 {b.event.venue} • 🗓️ {new Date(b.event.date_time + "Z").toLocaleString()}
                    </p>
                  )}
                </div>

                {canCancel && (
                  <button
                    onClick={() => handleCancel(b.id)}
                    className="px-4 py-2 bg-red-600 hover:bg-red-700 text-white text-sm font-semibold rounded-lg cursor-pointer transition"
                  >
                    Cancel Booking
                  </button>
                )}
              </div>
            );
          })}
        </div>
      )}
    </div>
  );
}