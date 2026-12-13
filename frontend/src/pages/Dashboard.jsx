import { useEffect, useState } from "react";
import api from "../api";

const parseUtcDate = (dt) => {
  if (!dt) return new Date();
  return dt.endsWith("Z") || dt.includes("+") ? new Date(dt) : new Date(dt + "Z");
};

export default function Dashboard() {
  const [events, setEvents] = useState([]);
  const [filters, setFilters] = useState({ name: "", venue: "", category: "", max_price: "" });
  const [ticketCounts, setTicketCounts] = useState({});
  const [statusMsg, setStatusMsg] = useState({ type: "", text: "" });

  const fetchEvents = async (useSearch = false) => {
    try {
      if (useSearch) {
        const params = {};
        if (filters.name) params.name = filters.name;
        if (filters.venue) params.venue = filters.venue;
        if (filters.category) params.category = filters.category;
        if (filters.max_price) params.max_price = filters.max_price;
        const res = await api.get("/events/search", { params });
        setEvents(res.data);
      } else {
        const res = await api.get("/events");
        setEvents(res.data);
      }
    } catch {
      setStatusMsg({ type: "error", text: "Failed to load events. Make sure the backend server is running." });
    }
  };

  useEffect(() => {
    fetchEvents();
  }, []);

  const handleBook = async (eventId) => {
    const tickets = parseInt(ticketCounts[eventId] || 1, 10);
    setStatusMsg({ type: "", text: "" });
    try {
      await api.post(`/events/${eventId}/book`, { tickets });
      setStatusMsg({ type: "success", text: `Successfully booked ${tickets} ticket(s)!` });
      fetchEvents();
    } catch (err) {
      setStatusMsg({
        type: "error",
        text: err.response?.data?.detail || "Booking failed",
      });
    }
  };

  const handleReset = () => {
    setFilters({ name: "", venue: "", category: "", max_price: "" });
    fetchEvents(false);
  };

  return (
    <div className="max-w-6xl mx-auto px-4 py-8">
      <h1 className="text-3xl font-bold text-gray-900 mb-6">Upcoming Events</h1>

      {/* Search & Filter Bar */}
      <div className="bg-white p-4 rounded-xl shadow-sm border border-gray-100 mb-6 grid grid-cols-1 md:grid-cols-5 gap-3">
        <input
          type="text"
          placeholder="Search name..."
          value={filters.name}
          onChange={(e) => setFilters({ ...filters, name: e.target.value })}
          className="px-3 py-2 border rounded-lg text-sm"
        />
        <input
          type="text"
          placeholder="Venue..."
          value={filters.venue}
          onChange={(e) => setFilters({ ...filters, venue: e.target.value })}
          className="px-3 py-2 border rounded-lg text-sm"
        />
        <select
          value={filters.category}
          onChange={(e) => setFilters({ ...filters, category: e.target.value })}
          className="px-3 py-2 border rounded-lg text-sm"
        >
          <option value="">All Categories</option>
          <option value="concert">Concert</option>
          <option value="conference">Conference</option>
          <option value="sports">Sports</option>
          <option value="theatre">Theatre</option>
        </select>
        <input
          type="number"
          placeholder="Max price (₹)"
          value={filters.max_price}
          onChange={(e) => setFilters({ ...filters, max_price: e.target.value })}
          className="px-3 py-2 border rounded-lg text-sm"
        />
        <div className="flex gap-2">
          <button
            onClick={() => fetchEvents(true)}
            className="flex-1 bg-indigo-600 hover:bg-indigo-700 text-white text-sm font-medium py-2 rounded-lg cursor-pointer"
          >
            Search
          </button>
          <button
            onClick={handleReset}
            className="px-3 bg-gray-100 hover:bg-gray-200 text-gray-700 text-sm rounded-lg cursor-pointer"
          >
            Reset
          </button>
        </div>
      </div>

      {statusMsg.text && (
        <div
          className={`mb-6 p-3 rounded-lg text-sm ${
            statusMsg.type === "success"
              ? "bg-green-50 text-green-700"
              : "bg-red-50 text-red-700"
          }`}
        >
          {statusMsg.text}
        </div>
      )}

      {events.length === 0 ? (
        <p className="text-gray-500 text-center py-12">
          No upcoming events found. Log in as an Admin and create one in the Admin Panel!
        </p>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {events.map((ev) => {
            const eventDate = parseUtcDate(ev.date_time);
            const isPast = eventDate <= new Date();
            const isSoldOut = ev.seats_available <= 0;
            const disabled = isPast || isSoldOut;

            return (
              <div
                key={ev.id}
                className="bg-white rounded-xl shadow-sm border border-gray-100 p-5 flex flex-col justify-between"
              >
                <div>
                  <div className="flex justify-between items-start mb-2">
                    <span className="text-xs font-semibold uppercase px-2.5 py-1 rounded-full bg-indigo-50 text-indigo-700">
                      {ev.category}
                    </span>
                    <span className="text-xs text-gray-400 font-mono">{ev.event_code}</span>
                  </div>
                  <h3 className="text-lg font-bold text-gray-900 mb-1">{ev.name}</h3>
                  <p className="text-sm text-gray-600 mb-1">📍 {ev.venue}</p>
                  <p className="text-sm text-gray-600 mb-3">
                    🗓️ {eventDate.toLocaleString()}
                  </p>
                </div>

                <div className="pt-4 border-t border-gray-100">
                  <div className="flex justify-between items-center mb-3">
                    <span className="text-lg font-bold text-gray-900">₹{ev.ticket_price}</span>
                    <span
                      className={`text-sm font-medium ${
                        isSoldOut ? "text-red-600" : "text-green-600"
                      }`}
                    >
                      {isSoldOut ? "Sold Out" : `${ev.seats_available} seats left`}
                    </span>
                  </div>

                  <div className="flex gap-2">
                    <input
                      type="number"
                      min={1}
                      max={ev.seats_available || 1}
                      disabled={disabled}
                      value={ticketCounts[ev.id] || 1}
                      onChange={(e) =>
                        setTicketCounts({ ...ticketCounts, [ev.id]: e.target.value })
                      }
                      className="w-20 px-2 py-2 border rounded-lg text-sm text-center disabled:bg-gray-100"
                    />
                    <button
                      disabled={disabled}
                      onClick={() => handleBook(ev.id)}
                      className="flex-1 py-2 rounded-lg text-sm font-semibold text-white bg-indigo-600 hover:bg-indigo-700 disabled:bg-gray-300 disabled:cursor-not-allowed cursor-pointer transition"
                    >
                      {isPast ? "Started" : isSoldOut ? "Sold Out" : "Book Now"}
                    </button>
                  </div>
                </div>
              </div>
            );
          })}
        </div>
      )}
    </div>
  );
}