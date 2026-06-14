import React from 'react';
import { Link, useNavigate } from 'react-router-dom';
import LoginForm from '../../features/auth/LoginForm';

const LoginPage = () => {
  const navigate = useNavigate();

  const handleSuccess = () => {
    navigate('/dashboard'); // Will redirect properly based on role later
  };

  return (
    <>
      <div>
        <h2 className="mt-6 text-center text-3xl font-extrabold text-gray-900 dark:text-white">
          Sign in to your account
        </h2>
        <p className="mt-2 text-center text-sm text-gray-600 dark:text-gray-400">
          Or{' '}
          <Link to="/register" className="font-medium text-indigo-600 hover:text-indigo-500">
            create a new citizen account
          </Link>
        </p>
      </div>
      <div className="mt-8">
        <LoginForm onSuccess={handleSuccess} />
      </div>
    </>
  );
};

export default LoginPage;
