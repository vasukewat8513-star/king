import React from 'react';
import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
import Login from './ Login';
import Home from './ Home';
import Fee from './Fee';

function App() {
  return (
    <Router>
      <div>
        <header style={styles.header}>
          <h1>ERP App for Student</h1>
          <nav style={styles.nav}>
            <Link to="/" style={styles.link}>Home</Link>
            <Link to="/fee" style={styles.link}>Fee</Link>
            <Link to="/login" style={styles.link}>Login</Link>
          </nav>
        </header>

        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/fee" element={<Fee />} />
          <Route path="/login" element={<Login />} />
        </Routes>
      </div>
    </Router>
  );
}

const styles = {
  header: {
    backgroundColor: '#007bff',
    color: 'white',
    padding: '10px 20px'
  },
  nav: {
    marginTop: '10px'
  },
  link: {
    color: 'white',
    marginRight: '15px',
    textDecoration: 'none',
    fontWeight: 'bold'
  }
};

export default App;
