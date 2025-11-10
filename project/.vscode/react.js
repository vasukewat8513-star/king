// import React, { useState } from 'react';

// const RegisterPage = () => {
//   const [form, setForm] = useState({
//     username: '',
//     email: '',
//     password: '',
//     confirmPassword: ''
//   });
//   const [error, setError] = useState('');
//   const [success, setSuccess] = useState('');

//   const handleChange = (e) => {
//     setForm({ ...form, [e.target.name]: e.target.value });
//   };

//   const handleSubmit = (e) => {
//     e.preventDefault();
//     setError('');
//     setSuccess('');

//     if (!form.username || !form.email || !form.password || !form.confirmPassword) {
//       setError('All fields are required.');
//       return;
//     }
//     if (form.password !== form.confirmPassword) {
//       setError('Passwords do not match.');
//       return;
//     }

//     // Here you can implement actual registration logic (e.g. API call)
//     // For demonstration, we'll assume registration is successful
//     setSuccess('Registration successful!');
//   };

//   return (
//     <div style={{ maxWidth: 400, margin: 'auto', padding: 20 }}>
//       <h2>Register</h2>
//       <form onSubmit={handleSubmit}>
//         <div style={{ marginBottom: 10 }}>
//           <label>Username:</label>
//           <input
//             type="text"
//             name="username"
//             value={form.username}
//             onChange={handleChange}
//             style={{ width: '100%' }}
//           />
//         </div>
//         <div style={{ marginBottom: 10 }}>
//           <label>Email:</label>
//           <input
//             type="email"
//             name="email"
//             value={form.email}
//             onChange={handleChange}
//             style={{ width: '100%' }}
//           />
//         </div>
//         <div style={{ marginBottom: 10 }}>
//           <label>Password:</label>
//           <input
//             type="password"
//             name="password"
//             value={form.password}
//             onChange={handleChange}
//             style={{ width: '100%' }}
//           />
//         </div>
//         <div style={{ marginBottom: 10 }}>
//           <label>Confirm Password:</label>
//           <input
//             type="password"
//             name="confirmPassword"
//             value={form.confirmPassword}
//             onChange={handleChange}
//             style={{ width: '100%' }}
//           />
//         </div>
//         {error && <div style={{ color: 'red', marginBottom: 10 }}>{error}</div>}
//         {success && <div style={{ color: 'green', marginBottom: 10 }}>{success}</div>}
//         <button type="submit" style={{ width: '100%' }}>Register</button>
//       </form>
//     </div>
//   );
// };

// export default RegisterPage;