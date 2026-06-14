import React from 'react';
import { Link, useNavigate } from 'react-router-dom';
import RegisterForm from '../../features/auth/RegisterForm';

const RegisterPage = () => {
  const navigate = useNavigate();

  const handleSuccess = () => {
    navigate('/dashboard');
  };

  return (
    <>
      <div>
        <h2 className="mt-6 text-center text-3xl font-extrabold text-gray-900 dark:text-white">
          Create Citizen Account
        </h2>
        <p className="mt-2 text-center text-sm text-gray-600 dark:text-gray-400">
          Already have an account?{' '}
          <Link to="/login" className="font-medium text-indigo-600 hover:text-indigo-500">
            Sign in instead
          </Link>
        </p>
      </div>
      <div className="mt-8">
        <RegisterForm onSuccess={handleSuccess} />
      </div>
    </>
  );
};

export default RegisterPage;
