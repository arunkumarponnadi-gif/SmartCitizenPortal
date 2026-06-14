import React, { useState } from 'react';
import { useAuth } from '../../store/AuthContext';
import Input from '../../components/common/Input';
import Button from '../../components/common/Button';

const RegisterForm = ({ onSuccess }) => {
  const { register } = useAuth();
  const [formData, setFormData] = useState({ 
    first_name: '', 
    last_name: '', 
    email: '', 
    phone: '', 
    password: '',
    confirm_password: ''
  });
  const [errors, setErrors] = useState({});
  const [isLoading, setIsLoading] = useState(false);
  const [serverError, setServerError] = useState('');

  const validate = () => {
    const newErrors = {};
    if (!formData.first_name) newErrors.first_name = 'First name is required';
    if (!formData.last_name) newErrors.last_name = 'Last name is required';
    if (!formData.email) newErrors.email = 'Email is required';
    else if (!/\S+@\S+\.\S+/.test(formData.email)) newErrors.email = 'Email is invalid';
    if (!formData.password) newErrors.password = 'Password is required';
    else if (formData.password.length < 6) newErrors.password = 'Password must be at least 6 characters';
    if (formData.password !== formData.confirm_password) newErrors.confirm_password = 'Passwords do not match';
    
    return newErrors;
  };

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.id]: e.target.value });
    if (errors[e.target.id]) {
      setErrors({ ...errors, [e.target.id]: '' });
    }
    setServerError('');
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    const validationErrors = validate();
    
    if (Object.keys(validationErrors).length > 0) {
      setErrors(validationErrors);
      return;
    }

    setIsLoading(true);
    // Remove confirm_password before sending to API
    const { confirm_password, ...apiData } = formData;
    
    const result = await register(apiData);
    setIsLoading(false);

    if (result.success) {
      if (onSuccess) onSuccess();
    } else {
      setServerError(result.error || 'Registration failed');
    }
  };

  return (
    <form className="space-y-5" onSubmit={handleSubmit}>
      {serverError && (
        <div className="p-3 bg-red-50 text-red-700 text-sm rounded-md border border-red-200">
          {serverError}
        </div>
      )}
      
      <div className="grid grid-cols-1 gap-5 sm:grid-cols-2">
        <Input
          id="first_name"
          label="First Name"
          type="text"
          value={formData.first_name}
          onChange={handleChange}
          error={errors.first_name}
        />
        <Input
          id="last_name"
          label="Last Name"
          type="text"
          value={formData.last_name}
          onChange={handleChange}
          error={errors.last_name}
        />
      </div>

      <Input
        id="email"
        label="Email address"
        type="email"
        value={formData.email}
        onChange={handleChange}
        error={errors.email}
      />
      
      <Input
        id="phone"
        label="Phone Number (Optional)"
        type="tel"
        value={formData.phone}
        onChange={handleChange}
        error={errors.phone}
      />

      <Input
        id="password"
        label="Password"
        type="password"
        value={formData.password}
        onChange={handleChange}
        error={errors.password}
      />

      <Input
        id="confirm_password"
        label="Confirm Password"
        type="password"
        value={formData.confirm_password}
        onChange={handleChange}
        error={errors.confirm_password}
      />

      <Button type="submit" isLoading={isLoading} className="mt-6">
        Create Account
      </Button>
    </form>
  );
};

export default RegisterForm;
