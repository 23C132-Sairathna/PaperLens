import React, { useState } from 'react';
import PaperAnalyzer from './components/PaperAnalyzer';
import Login from './components/Login';
import Signup from './components/Signup';
import './index.css';

export default function App() {
  const [user, setUser] = useState(null);
  const [showSignup, setShowSignup] = useState(false);

  const handleLogin = (userData) => {
    setUser(userData);
  };

  const handleSignup = (userData) => {
    setUser(userData);
  };

  const handleLogout = () => {
    setUser(null);
  };

  // If user is not logged in, show login or signup
  if (!user) {
    if (showSignup) {
      return <Signup onSignup={handleSignup} onSwitchToLogin={() => setShowSignup(false)} />;
    }
    return <Login onLogin={handleLogin} onSwitchToSignup={() => setShowSignup(true)} />;
  }

  // User is logged in, show main app
  return (
    <div className="App">
      <PaperAnalyzer user={user} onLogout={handleLogout} />
    </div>
  );
}
