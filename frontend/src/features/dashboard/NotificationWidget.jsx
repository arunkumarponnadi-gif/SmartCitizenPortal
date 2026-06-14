import React from 'react';
import { Bell, Info, CheckCircle, AlertTriangle } from 'lucide-react';

const NotificationWidget = ({ notifications = [] }) => {
  const getIcon = (type) => {
    switch(type) {
      case 'success': return <CheckCircle className="text-green-500" size={20} />;
      case 'warning': return <AlertTriangle className="text-yellow-500" size={20} />;
      default: return <Info className="text-blue-500" size={20} />;
    }
  };

  // Dummy notifications if none passed
  const displayNotifs = notifications.length > 0 ? notifications : [
    { id: 1, message: "Welcome to the Smart Citizen Portal!", type: 'info', time: 'Just now' },
    { id: 2, message: "Complete your profile to submit complaints faster.", type: 'warning', time: '2 hours ago' }
  ];

  return (
    <div className="bg-white dark:bg-slate-800 shadow rounded-xl">
      <div className="px-6 py-5 border-b border-gray-200 dark:border-slate-700">
        <h3 className="text-lg leading-6 font-medium text-gray-900 dark:text-white flex items-center">
          <Bell className="mr-2 text-indigo-500" size={20} />
          Recent Notifications
        </h3>
      </div>
      <ul className="divide-y divide-gray-200 dark:divide-slate-700">
        {displayNotifs.map((notif) => (
          <li key={notif.id} className="p-6 hover:bg-gray-50 dark:hover:bg-slate-700/50 transition-colors">
            <div className="flex space-x-3">
              <div className="flex-shrink-0">
                {getIcon(notif.type)}
              </div>
              <div className="flex-1 space-y-1">
                <p className="text-sm font-medium text-gray-900 dark:text-white">
                  {notif.message}
                </p>
                <p className="text-xs text-gray-500 dark:text-gray-400">
                  {notif.time}
                </p>
              </div>
            </div>
          </li>
        ))}
      </ul>
    </div>
  );
};

export default NotificationWidget;
