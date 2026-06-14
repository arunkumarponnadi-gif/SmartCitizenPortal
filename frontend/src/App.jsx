import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { AuthProvider } from './store/AuthContext';
import AuthLayout from './layouts/AuthLayout';
import DashboardLayout from './layouts/DashboardLayout';

import LoginPage from './pages/public/LoginPage';
import RegisterPage from './pages/public/RegisterPage';
import CitizenDashboard from './pages/citizen/CitizenDashboard';

// Placeholder components for future implementation
const OfficerDashboard = () => <div>Officer Dashboard Component (Protected)</div>;
const AdminDashboard = () => <div>Admin Dashboard Component (Protected)</div>;
const Unauthorized = () => <div>Unauthorized: You don't have access to this page.</div>;

function App() {
  return (
    <AuthProvider>
      <Router>
        <Routes>
          {/* Public Routes (Auth Layout) */}
          <Route element={<AuthLayout />}>
            <Route path="/login" element={<LoginPage />} />
            <Route path="/register" element={<RegisterPage />} />
          </Route>

          {/* Citizen Protected Routes */}
          <Route element={<DashboardLayout allowedRoles={['Citizen']} />}>
            <Route path="/dashboard" element={<CitizenDashboard />} />
            {/* Future routes: /complaints/new, /complaints/:id, /profile */}
          </Route>

          {/* Officer Protected Routes */}
          <Route element={<DashboardLayout allowedRoles={['Officer']} />}>
            <Route path="/officer" element={<OfficerDashboard />} />
            {/* Future routes: /officer/complaints, /officer/assignments */}
          </Route>

          {/* Admin Protected Routes */}
          <Route element={<DashboardLayout allowedRoles={['Admin']} />}>
            <Route path="/admin" element={<AdminDashboard />} />
            {/* Future routes: /admin/users, /admin/analytics, /admin/departments */}
          </Route>

          {/* Catch-all */}
          <Route path="/unauthorized" element={<Unauthorized />} />
          <Route path="/" element={<Navigate to="/login" replace />} />
          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </Router>
    </AuthProvider>
  );
}

export default App;
