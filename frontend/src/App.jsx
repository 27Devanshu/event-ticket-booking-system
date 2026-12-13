import { useState } from "react";
import { BrowserRouter, Routes, Route, Link, Navigate } from "react-router-dom";
import AuthPage from "./pages/AuthPage";
import Dashboard from "./pages/Dashboard";
import MyBookings from "./pages/MyBookings";
import AdminPanel from "./pages/AdminPanel";

export default function App() {
  const [user, setUser] = useState(() => {
    const token = localStorage.getItem("token");
    const email = localStorage.getItem("email");
    const role = localStorage.getItem("role");
    return token ? { email, role } : null;
  });

  const handleLogout = () => {
    localStorage.clear();
    setUser(null);
  };

  return (
    <BrowserRouter>
      <div className="min-h-screen bg-gray-50">
        <nav className="bg-white border-b border-gray-200 px-6 py-3 flex items-center justify-between">
          <Link to="/" className="text-xl font-bold text-indigo-600">
            🎟️ EventBook
          </Link>

          <div className="flex items-center gap-5 text-sm font-medium">
            {user ? (
              <>
                <Link to="/" className="text-gray-700 hover:text-indigo-600">
                  Events
                </Link>
                <Link to="/bookings" className="text-gray-700 hover:text-indigo-600">
                  My Bookings
                </Link>
                {user.role === "admin" && (
                  <Link to="/admin" className="text-gray-700 hover:text-indigo-600">
                    Admin Panel
                  </Link>
                )}
                <span className="text-xs text-gray-400 hidden sm:inline">
                  {user.email} ({user.role})
                </span>
                <button
                  onClick={handleLogout}
                  className="px-3 py-1.5 bg-gray-100 hover:bg-gray-200 text-gray-800 rounded-lg cursor-pointer"
                >
                  Logout
                </button>
              </>
            ) : (
              <Link
                to="/auth"
                className="px-4 py-1.5 bg-indigo-600 text-white rounded-lg hover:bg-indigo-700"
              >
                Login / Register
              </Link>
            )}
          </div>
        </nav>

        <Routes>
          <Route
            path="/auth"
            element={user ? <Navigate to="/" /> : <AuthPage onAuthSuccess={setUser} />}
          />
          <Route
            path="/"
            element={user ? <Dashboard /> : <Navigate to="/auth" />}
          />
          <Route
            path="/bookings"
            element={user ? <MyBookings /> : <Navigate to="/auth" />}
          />
          <Route
            path="/admin"
            element={
              user && user.role === "admin" ? <AdminPanel /> : <Navigate to="/" />
            }
          />
        </Routes>
      </div>
    </BrowserRouter>
  );
}