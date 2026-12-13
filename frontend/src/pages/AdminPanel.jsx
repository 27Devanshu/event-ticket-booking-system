import { useEffect, useState } from "react";
import api from "../api";

const emptyForm = {
  event_code: "",
  name: "",
  venue: "",
  category: "concert",
  date_time: "",
  ticket_price: "",
  seats_available: "",
};

export default function AdminPanel() {
  const [events, setEvents] = useState([]);
  const [form, setForm] = useState(emptyForm);
  const [editingId, setEditingId] = useState(null);
  const [seatInputs, setSeatInputs] = useState({});
  const [msg, setMsg] = useState({ type: "", text: "" });

  const fetchAllEvents = async () => {
    try {
      const res = await api.get("/events/search");
      setEvents(res.data);
    } catch {
      setMsg({ type: "error", text: "Failed to load events" });
    }
  };

  useEffect(() => {
    fetchAllEvents();
  }, []);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setMsg({ type: "", text: "" });
    const payload = {
      ...form,
      ticket_price: parseFloat(form.ticket_price),
      seats_available: parseInt(form.seats_available, 10),
      date_time: new Date(form.date_time).toISOString(),
    };

    try {
      if (editingId) {
        await api.put(`/events/${editingId}`, payload);
        setMsg({ type: "success", text: "Event updated!" });
      } else {
        await api.post("/events", payload);
        setMsg({ type: "success", text: "Event created!" });
      }
      setForm(emptyForm);
      setEditingId(null);
      fetchAllEvents();
    } catch (err) {
      setMsg({ type: "error", text: err.response?.data?.detail || "Action failed" });
    }
  };

  const handleEdit = (ev) => {
    setEditingId(ev.id);
    setForm({
      event_code: ev.event_code,
      name: ev.name,
      venue: ev.venue,
      category: ev.category,
      date_time: ev.date_time.slice(0, 16),
      ticket_price: ev.ticket_price,
      seats_available: ev.seats_available,
    });
  };

  const handleDelete = async (id) => {
    if (!window.confirm("Delete this event?")) return;
    try {
      await api.delete(`/events/${id}`);
      setMsg({ type: "success", text: "Event deleted." });
      fetchAllEvents();
    } catch (err) {
      setMsg({ type: "error", text: err.response?.data?.detail || "Delete failed" });
    }
  };

  const handleAddSeats = async (id) => {
    const seats = parseInt(seatInputs[id] || 0, 10);
    if (seats < 1) return;
    try {
      await api.post(`/events/${id}/add-seats`, { seats });
      setMsg({ type: "success", text: `Added ${seats} seats!` });
      setSeatInputs({ ...seatInputs, [id]: "" });
      fetchAllEvents();
    } catch (err) {
      setMsg({ type: "error", text: err.response?.data?.detail || "Could not add seats" });
    }
  };

  return (
    <div className="max-w-5xl mx-auto px-4 py-8">
      <h1 className="text-3xl font-bold text-gray-900 mb-6">Admin Event Manager</h1>

      {msg.text && (
        <div
          className={`mb-6 p-3 rounded-lg text-sm ${
            msg.type === "success" ? "bg-green-50 text-green-700" : "bg-red-50 text-red-700"
          }`}
        >
          {msg.text}
        </div>
      )}

      {/* Create / Edit Form */}
      <form
        onSubmit={handleSubmit}
        className="bg-white p-6 rounded-xl shadow-sm border border-gray-100 mb-8 grid grid-cols-1 md:grid-cols-2 gap-4"
      >
        <h2 className="md:col-span-2 text-lg font-bold text-gray-800">
          {editingId ? "Edit Event" : "Create New Event"}
        </h2>

        <input
          required
          placeholder="Event Code (e.g. CON-001)"
          value={form.event_code}
          onChange={(e) => setForm({ ...form, event_code: e.target.value })}
          className="px-3 py-2 border rounded-lg text-sm"
        />
        <input
          required
          placeholder="Event Name"
          value={form.name}
          onChange={(e) => setForm({ ...form, name: e.target.value })}
          className="px-3 py-2 border rounded-lg text-sm"
        />
        <input
          required
          placeholder="Venue"
          value={form.venue}
          onChange={(e) => setForm({ ...form, venue: e.target.value })}
          className="px-3 py-2 border rounded-lg text-sm"
        />
        <select
          value={form.category}
          onChange={(e) => setForm({ ...form, category: e.target.value })}
          className="px-3 py-2 border rounded-lg text-sm"
        >
          <option value="concert">Concert</option>
          <option value="conference">Conference</option>
          <option value="sports">Sports</option>
          <option value="theatre">Theatre</option>
        </select>
        <input
          required
          type="datetime-local"
          value={form.date_time}
          onChange={(e) => setForm({ ...form, date_time: e.target.value })}
          className="px-3 py-2 border rounded-lg text-sm"
        />
        <input
          required
          type="number"
          min="0"
          step="0.01"
          placeholder="Ticket Price (₹)"
          value={form.ticket_price}
          onChange={(e) => setForm({ ...form, ticket_price: e.target.value })}
          className="px-3 py-2 border rounded-lg text-sm"
        />
        <input
          required
          type="number"
          min="0"
          placeholder="Seats Available"
          value={form.seats_available}
          onChange={(e) => setForm({ ...form, seats_available: e.target.value })}
          className="px-3 py-2 border rounded-lg text-sm"
        />

        <div className="md:col-span-2 flex gap-3">
          <button
            type="submit"
            className="px-6 py-2 bg-indigo-600 hover:bg-indigo-700 text-white font-semibold rounded-lg text-sm cursor-pointer"
          >
            {editingId ? "Update Event" : "Add Event"}
          </button>
          {editingId && (
            <button
              type="button"
              onClick={() => {
                setEditingId(null);
                setForm(emptyForm);
              }}
              className="px-4 py-2 bg-gray-100 hover:bg-gray-200 text-gray-700 rounded-lg text-sm cursor-pointer"
            >
              Cancel Edit
            </button>
          )}
        </div>
      </form>

      {/* Manage Existing Events */}
      <div className="space-y-3">
        {events.map((ev) => (
          <div
            key={ev.id}
            className="bg-white p-4 rounded-xl shadow-sm border border-gray-100 flex flex-col md:flex-row md:items-center justify-between gap-4"
          >
            <div>
              <h3 className="font-bold text-gray-900">
                {ev.name} <span className="text-xs font-mono text-gray-400">({ev.event_code})</span>
              </h3>
              <p className="text-sm text-gray-600">
                {ev.venue} • ₹{ev.ticket_price} • <strong>{ev.seats_available} seats</strong>
              </p>
            </div>

            <div className="flex flex-wrap items-center gap-2">
              <input
                type="number"
                min="1"
                placeholder="+Seats"
                value={seatInputs[ev.id] || ""}
                onChange={(e) => setSeatInputs({ ...seatInputs, [ev.id]: e.target.value })}
                className="w-20 px-2 py-1.5 border rounded-lg text-sm"
              />
              <button
                onClick={() => handleAddSeats(ev.id)}
                className="px-3 py-1.5 bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-semibold rounded-lg cursor-pointer"
              >
                Add Seats
              </button>
              <button
                onClick={() => handleEdit(ev)}
                className="px-3 py-1.5 bg-amber-500 hover:bg-amber-600 text-white text-xs font-semibold rounded-lg cursor-pointer"
              >
                Edit
              </button>
              <button
                onClick={() => handleDelete(ev.id)}
                className="px-3 py-1.5 bg-red-600 hover:bg-red-700 text-white text-xs font-semibold rounded-lg cursor-pointer"
              >
                Delete
              </button>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}