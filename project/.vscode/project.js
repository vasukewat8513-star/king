import React, { useState, useEffect } from 'react';

// --- SVG Icon Components ---

const HomeIcon = () => (
    <svg xmlns="http://www.w3.org/2000/svg" className="h-6 w-6 mx-auto" fill="none" viewBox="0 0 24 24" stroke="currentColor" strokeWidth={2}>
        <path strokeLinecap="round" strokeLinejoin="round" d="M3 12l2-2m0 0l7-7 7 7M5 10v10a1 1 0 001 1h3m10-11l2 2m-2-2v10a1 1 0 01-1 1h-3m-6 0a1 1 0 001-1v-4a1 1 0 011-1h2a1 1 0 011 1v4a1 1 0 001 1m-6 0h6" />
    </svg>
);

const AssignmentIcon = () => (
    <svg xmlns="http://www.w3.org/2000/svg" className="h-6 w-6 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor" strokeWidth={2}>
        <path strokeLinecap="round" strokeLinejoin="round" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
    </svg>
);

const TimeTableIcon = () => (
    <svg xmlns="http://www.w3.org/2000/svg" className="h-6 w-6 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor" strokeWidth={2}>
        <path strokeLinecap="round" strokeLinejoin="round" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z" />
    </svg>
);

const AttendanceIcon = () => (
    <svg xmlns="http://www.w3.org/2000/svg" className="h-6 w-6 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor" strokeWidth={2}>
        <path strokeLinecap="round" strokeLinejoin="round" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2m-6 9l2 2 4-4" />
    </svg>
);

const GradesIcon = () => (
    <svg xmlns="http://www.w3.org/2000/svg" className="h-6 w-6 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor" strokeWidth={2}>
        <path strokeLinecap="round" strokeLinejoin="round" d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" />
    </svg>
);

const UserIcon = ({ className }) => <svg xmlns="http://www.w3.org/2000/svg" className={className} fill="none" viewBox="0 0 24 24" stroke="currentColor"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z" /></svg>;
const MailIcon = ({ className }) => <svg xmlns="http://www.w3.org/2000/svg" className={className} fill="none" viewBox="0 0 24 24" stroke="currentColor"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z" /></svg>;
const LockIcon = ({ className }) => <svg xmlns="http://www.w3.org/2000/svg" className={className} fill="none" viewBox="0 0 24 24" stroke="currentColor"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 15v2m-6 4h12a2 2 0 002-2v-6a2 2 0 00-2-2H6a2 2 0 00-2 2v6a2 2 0 002 2zm10-10V7a4 4 0 00-8 0v4h8z" /></svg>;
const EyeIcon = ({ className }) => <svg xmlns="http://www.w3.org/2000/svg" className={className} fill="none" viewBox="0 0 24 24" stroke="currentColor"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 12a3 3 0 11-6 0 3 3 0 016 0z" /><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z" /></svg>;
const EyeOffIcon = ({ className }) => <svg xmlns="http://www.w3.org/2000/svg" className={className} fill="none" viewBox="0 0 24 24" stroke="currentColor"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13.875 18.825A10.05 10.05 0 0112 19c-4.478 0-8.268-2.943-9.542-7 .525-1.666 1.34-3.14 2.342-4.375m2.358-2.358A9.953 9.953 0 0112 5c4.478 0 8.268 2.943 9.542 7a10.05 10.05 0 01-2.342 4.375m-2.358 2.358l-3.536-3.536M9.879 9.879l4.243 4.243" /></svg>;

// --- Helper Components ---
const InputField = ({ id, label, type, value, onChange, error, placeholder, icon, children }) => (
    <div className="mb-4">
        <label htmlFor={id} className="block text-sm font-semibold mb-2 text-gray-700">{label}</label>
        <div className="relative">
            <span className="absolute inset-y-0 left-0 flex items-center pl-3">
                {icon}
            </span>
            <input
                type={type} id={id} value={value} onChange={onChange}
                className={`w-full pl-10 pr-4 py-3 bg-white/70 border ${error ? 'border-red-500' : 'border-gray-300'} rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500 transition-all duration-300`}
                placeholder={placeholder} required
            />
            {children}
        </div>
        {error && <p className="text-red-500 text-xs mt-1">{error}</p>}
    </div>
);


const PasswordStrengthMeter = ({ password }) => {
    const getStrength = () => {
        let score = 0;
        if (!password) return 0;
        if (password.length >= 8) score++;
        if (/[A-Z]/.test(password)) score++;
        if (/[0-9]/.test(password)) score++;
        if (/[^A-Za-z0-9]/.test(password)) score++;
        return score;
    };

    const strength = getStrength();
    const strengthLabels = ['Weak', 'Fair', 'Good', 'Strong'];
    const strengthColors = ['bg-red-500', 'bg-yellow-500', 'bg-blue-500', 'bg-green-500'];

    return (
        <div className="w-full mt-2">
            <div className="flex space-x-1">
                {Array.from({ length: 4 }).map((_, idx) => (
                    <div key={idx} className={`h-1.5 flex-1 rounded-full ${idx < strength ? strengthColors[strength - 1] : 'bg-gray-300'}`}></div>
                ))}
            </div>
            {password && <p className="text-xs text-right mt-1 font-semibold" style={{ color: strengthColors[strength - 1]?.replace('bg-', '').replace('-500', '') }}>
                {strengthLabels[strength - 1]}
            </p>}
        </div>
    );
};


// --- UI Components ---
const LoginPage = ({ onSwitchMode }) => {
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [showPassword, setShowPassword] = useState(false);
  const [errors, setErrors] = useState({});
  const [isSubmitting, setIsSubmitting] = useState(false);

  const validateForm = () => {
    let newErrors = {};
    if (!username) newErrors.username = 'Username is required.';
    if (!password) newErrors.password = 'Password is required.';
    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const handleSubmit = (event) => {
    event.preventDefault();
    if (validateForm()) {
      setIsSubmitting(true);
      setTimeout(() => {
        setIsSubmitting(false);
        console.log(`Login successful for user: ${username}`);
      }, 1500);
    }
  };

  return (
    <div className="bg-white/60 backdrop-blur-xl rounded-2xl shadow-xl p-8 w-full">
        <div className="text-center mb-6">
            <h2 className="text-3xl font-bold text-gray-800">Login</h2>
            <div className="w-20 h-1 bg-blue-600 mx-auto mt-2 rounded-full"></div>
            <p className="text-gray-600 mt-3">Access your account</p>
        </div>
        <form onSubmit={handleSubmit} noValidate>
            <InputField
                id="username" label="Username" type="text" value={username} onChange={(e) => setUsername(e.target.value)}
                error={errors.username} placeholder="e.g., john.doe"
                icon={<UserIcon className="h-5 w-5 text-gray-400" />}
            />
            <InputField
                id="password" label="Password" type={showPassword ? 'text' : 'password'} value={password}
                onChange={(e) => setPassword(e.target.value)} error={errors.password} placeholder="••••••••"
                icon={<LockIcon className="h-5 w-5 text-gray-400" />}
            >
                <button type="button" onClick={() => setShowPassword(!showPassword)} className="absolute inset-y-0 right-0 flex items-center pr-3 cursor-pointer">
                    {showPassword ? <EyeOffIcon className="h-5 w-5 text-gray-500" /> : <EyeIcon className="h-5 w-5 text-gray-500" />}
                </button>
            </InputField>
            
            <button
                type="submit" disabled={isSubmitting}
                className="w-full mt-4 bg-blue-600 text-white font-bold py-3 px-4 rounded-lg hover:bg-blue-700 focus:outline-none focus:ring-4 focus:ring-blue-300 transform hover:-translate-y-0.5 transition-all duration-150 disabled:bg-blue-400 disabled:cursor-not-allowed flex items-center justify-center"
            >
                {isSubmitting ? <svg className="animate-spin h-5 w-5 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24"><circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle><path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path></svg> : 'Login'}
            </button>
        </form>
        <p className="text-center text-gray-600 text-sm mt-6">
            Don't have an account?{' '}
            <button onClick={onSwitchMode} className="font-semibold text-blue-600 hover:underline">
                Register
            </button>
        </p>
    </div>
  );
};

const RegistrationPage = ({ onSwitchMode }) => {
  const [formData, setFormData] = useState({ name: '', email: '', password: '', confirmPassword: '' });
  const [errors, setErrors] = useState({});
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [showPassword, setShowPassword] = useState(false);
  const [showConfirmPassword, setShowConfirmPassword] = useState(false);

  const validateForm = () => {
    let newErrors = {};
    if (!formData.name) newErrors.name = 'Full name is required.';
    if (!formData.email) {
        newErrors.email = 'Email is required.';
    } else if (!/\S+@\S+\.\S+/.test(formData.email)) {
        newErrors.email = 'Email address is invalid.';
    }
    if (!formData.password) {
        newErrors.password = 'Password is required.';
    } else if (formData.password.length < 8) {
        newErrors.password = 'Password must be at least 8 characters.';
    }
    if (formData.password !== formData.confirmPassword) {
        newErrors.confirmPassword = 'Passwords do not match.';
    }
    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const handleChange = (e) => {
    const { id, value } = e.target;
    setFormData(prev => ({ ...prev, [id]: value }));
  };
  
  const handleSubmit = (event) => {
    event.preventDefault();
    if (validateForm()) {
        setIsSubmitting(true);
        setTimeout(() => {
            setIsSubmitting(false);
            console.log('Registration successful for:', formData.email);
        }, 1500);
    }
  };

  return (
    <div className="bg-white/60 backdrop-blur-xl rounded-2xl shadow-xl p-8 w-full">
        <div className="text-center mb-6">
            <h2 className="text-3xl font-bold text-gray-800">Create Account</h2>
            <div className="w-20 h-1 bg-blue-600 mx-auto mt-2 rounded-full"></div>
            <p className="text-gray-600 mt-3">It's quick and easy</p>
        </div>
        <form onSubmit={handleSubmit} noValidate>
            <InputField id="name" label="Full Name" type="text" value={formData.name} onChange={handleChange} error={errors.name} placeholder="John Doe" icon={<UserIcon className="h-5 w-5 text-gray-400" />} />
            <InputField id="email" label="Email Address" type="email" value={formData.email} onChange={handleChange} error={errors.email} placeholder="you@example.com" icon={<MailIcon className="h-5 w-5 text-gray-400" />} />
            <InputField id="password" label="Password" type={showPassword ? 'text' : 'password'} value={formData.password} onChange={handleChange} error={errors.password} placeholder="Minimum 8 characters" icon={<LockIcon className="h-5 w-5 text-gray-400" />}>
                <button type="button" onClick={() => setShowPassword(!showPassword)} className="absolute inset-y-0 right-0 flex items-center pr-3 cursor-pointer">
                    {showPassword ? <EyeOffIcon className="h-5 w-5 text-gray-500" /> : <EyeIcon className="h-5 w-5 text-gray-500" />}
                </button>
            </InputField>
            <PasswordStrengthMeter password={formData.password} />
            
            <div className="mt-4">
              <InputField id="confirmPassword" label="Confirm Password" type={showConfirmPassword ? 'text' : 'password'} value={formData.confirmPassword} onChange={handleChange} error={errors.confirmPassword} placeholder="Re-enter your password" icon={<LockIcon className="h-5 w-5 text-gray-400" />}>
                  <button type="button" onClick={() => setShowConfirmPassword(!showConfirmPassword)} className="absolute inset-y-0 right-0 flex items-center pr-3 cursor-pointer">
                      {showConfirmPassword ? <EyeOffIcon className="h-5 w-5 text-gray-500" /> : <EyeIcon className="h-5 w-5 text-gray-500" />}
                  </button>
              </InputField>
            </div>
            <button
                type="submit" disabled={isSubmitting}
                className="w-full mt-4 bg-blue-600 text-white font-bold py-3 px-4 rounded-lg hover:bg-blue-700 focus:outline-none focus:ring-4 focus:ring-blue-300 transform hover:-translate-y-0.5 transition-all duration-150 disabled:bg-blue-400 flex items-center justify-center"
            >
                {isSubmitting ? <svg className="animate-spin h-5 w-5 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24"><circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle><path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path></svg> : 'Create Account'}
            </button>
        </form>
        <p className="text-center text-gray-600 text-sm mt-6">
            Already have an account?{' '}
            <button onClick={onSwitchMode} className="font-semibold text-blue-600 hover:underline">
                Login
            </button>
        </p>
    </div>
  );
};

const FeatureItem = ({ icon, title, description }) => (
    <div className="flex items-start space-x-4">
        <div className="flex-shrink-0 bg-white/20 p-3 rounded-full">
            {icon}
        </div>
        <div>
            <h3 className="font-bold text-lg">{title}</h3>
            <p className="text-gray-200 text-sm">{description}</p>
        </div>
    </div>
);

// --- Main App Component ---
export default function App() {
  const [authMode, setAuthMode] = useState('register');
  const [isLoaded, setIsLoaded] = useState(false);

  useEffect(() => {
    setIsLoaded(true);
  }, []);

  const navItems = [
    { name: 'Home', icon: <HomeIcon /> },
    { name: 'Assignment', icon: <AssignmentIcon /> },
    { name: 'Time Table', icon: <TimeTableIcon /> }
  ];

  return (
    <div className="min-h-screen bg-gradient-to-br from-indigo-500 via-purple-500 to-pink-500 font-sans text-white p-4 overflow-hidden">
      <main className={`flex flex-col items-center justify-center w-full min-h-full transition-opacity duration-1000 ease-in-out ${isLoaded ? 'opacity-100' : 'opacity-0'}`}>
        
        <h1 className="text-3xl md:text-4xl font-bold text-center mb-6" style={{textShadow: '2px 2px 4px rgba(0,0,0,0.5)'}}>
          {authMode === 'register' ? 'Register for ERP Portal' : 'Welcome to the ERP Portal'}
        </h1>

        <nav className="mb-8">
          <ul className="flex items-center space-x-8 sm:space-x-12">
            {navItems.map((item) => (
              <li key={item.name}>
                <a href="#" className="flex flex-col items-center text-white hover:text-gray-200 transition-colors duration-300 transform hover:scale-105">
                  <div className="bg-white/10 p-3 rounded-full backdrop-blur-sm">
                    {React.cloneElement(item.icon, {className: "h-6 w-6 text-white"})}
                  </div>
                  <span className="text-sm mt-2 font-semibold">{item.name}</span>
                </a>
              </li>
            ))}
          </ul>
        </nav>
        
        <div className={`w-full max-w-6xl flex flex-col lg:flex-row items-center ${authMode === 'login' ? 'justify-center' : 'justify-center'} gap-8 lg:gap-16`}>
            <section className={`w-full max-w-md transition-all duration-700 ease-in-out ${isLoaded ? 'opacity-100 translate-y-0' : 'opacity-0 translate-y-10'}`}>
                {authMode === 'login' 
                ? <LoginPage onSwitchMode={() => setAuthMode('register')} /> 
                : <RegistrationPage onSwitchMode={() => setAuthMode('login')} />
                }
            </section>

            {authMode === 'register' && (
                <section className={`w-full max-w-md text-white transition-all duration-700 ease-in-out delay-200 ${isLoaded ? 'opacity-100 translate-y-0' : 'opacity-0 translate-y-10'}`}>
                    <h2 className="text-3xl font-bold mb-6 text-center lg:text-left" style={{textShadow: '1px 1px 3px rgba(0,0,0,0.4)'}}>
                        Key Features
                    </h2>
                    <div className="space-y-6">
                        <FeatureItem 
                            icon={<AttendanceIcon />} 
                            title="Track Attendance" 
                            description="Stay updated with your attendance in real-time." 
                        />
                        <FeatureItem 
                            icon={<AssignmentIcon />} 
                            title="Manage Assignments" 
                            description="Submit and track assignments, all in one place." 
                        />
                         <FeatureItem 
                            icon={<GradesIcon />} 
                            title="View Your Grades" 
                            description="Access your exam results and performance analysis." 
                        />
                        <FeatureItem 
                            icon={<TimeTableIcon />} 
                            title="Dynamic Timetable" 
                            description="Your class schedule, updated live." 
                        />
                    </div>
                </section>
            )}
        </div>
      </main>
    </div>
  );
}

