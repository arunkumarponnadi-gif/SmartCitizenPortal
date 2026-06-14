import { Outlet } from 'react-router-dom';

const AuthLayout = () => {
  return (
    <div className="min-h-screen flex items-center justify-center bg-slate-50 dark:bg-slate-900">
      <div className="max-w-md w-full space-y-8 p-8 bg-white dark:bg-slate-800 rounded-xl shadow-lg">
        {/* Logo and Auth Header will go here */}
        <Outlet />
      </div>
    </div>
  );
};

export default AuthLayout;
