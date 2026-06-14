import React, { useState, useEffect } from 'react';
import { useAuth } from '../../store/AuthContext';
import api from '../../services/api';
import StatCard from '../../components/common/StatCard';
import RecentComplaintsTable from '../../features/dashboard/RecentComplaintsTable';
import NotificationWidget from '../../features/dashboard/NotificationWidget';
import { FileText, CheckCircle, Clock, AlertCircle } from 'lucide-react';

const CitizenDashboard = () => {
  const { user } = useAuth();
  const [complaints, setComplaints] = useState([]);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    const fetchComplaints = async () => {
      try {
        const response = await api.get('/complaints/');
        setComplaints(response.data);
      } catch (error) {
        console.error("Failed to fetch complaints", error);
      } finally {
        setIsLoading(false);
      }
    };
    fetchComplaints();
  }, []);

  // Calculate Statistics
  const total = complaints.length;
  const pending = complaints.filter(c => c.status === 'Pending').length;
  const inProgress = complaints.filter(c => c.status === 'In Progress').length;
  const resolved = complaints.filter(c => c.status === 'Resolved').length;

  if (isLoading) {
    return (
      <div className="flex justify-center items-center h-64">
        <div className="animate-spin rounded-full h-10 w-10 border-b-2 border-indigo-600"></div>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      <div className="md:flex md:items-center md:justify-between">
        <div className="flex-1 min-w-0">
          <h2 className="text-2xl font-bold leading-7 text-gray-900 dark:text-white sm:text-3xl sm:truncate">
            Welcome back, {user?.first_name}!
          </h2>
          <p className="mt-1 text-sm text-gray-500 dark:text-gray-400">
            Here's an overview of your recent activity and community issues.
          </p>
        </div>
        <div className="mt-4 flex md:mt-0 md:ml-4">
          <button
            type="button"
            className="inline-flex items-center px-4 py-2 border border-transparent rounded-md shadow-sm text-sm font-medium text-white bg-indigo-600 hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500"
            onClick={() => alert("File a new complaint feature coming soon!")}
          >
            File New Complaint
          </button>
        </div>
      </div>

      {/* Profile Summary Card */}
      <div className="bg-white dark:bg-slate-800 shadow rounded-xl p-6 flex items-center space-x-4 border-l-4 border-indigo-500">
        <div className="flex-shrink-0 h-16 w-16 rounded-full bg-indigo-100 dark:bg-slate-700 flex items-center justify-center text-indigo-600 dark:text-indigo-400 text-2xl font-bold">
          {user?.first_name?.charAt(0)}
        </div>
        <div>
          <h3 className="text-lg font-bold text-gray-900 dark:text-white">{user?.first_name} {user?.last_name}</h3>
          <p className="text-sm text-gray-500 dark:text-gray-400">{user?.email} • {user?.phone || 'No phone added'}</p>
          <div className="mt-2 inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-blue-100 text-blue-800">
            Citizen Profile
          </div>
        </div>
      </div>

      {/* Statistics Cards */}
      <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 lg:grid-cols-4">
        <StatCard
          title="Total Complaints"
          value={total}
          icon={FileText}
          colorClass="bg-indigo-500"
        />
        <StatCard
          title="Pending Review"
          value={pending}
          icon={Clock}
          colorClass="bg-yellow-500"
        />
        <StatCard
          title="In Progress"
          value={inProgress}
          icon={AlertCircle}
          colorClass="bg-blue-500"
        />
        <StatCard
          title="Resolved Issues"
          value={resolved}
          icon={CheckCircle}
          colorClass="bg-green-500"
          trend={{ value: '+2', label: 'this month', isPositive: true }}
        />
      </div>

      {/* Main Grid: Table & Notifications */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2">
          <RecentComplaintsTable complaints={complaints} />
        </div>
        <div className="lg:col-span-1">
          <NotificationWidget />
        </div>
      </div>
    </div>
  );
};

export default CitizenDashboard;
