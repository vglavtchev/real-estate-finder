import React, { useState, useEffect } from 'react';
import { Search, Settings, BarChart2, Home, Plus } from 'lucide-react';
import './App.css';

function App() {
  const [activeTab, setActiveTab] = useState('dashboard');

  return (
    <div className="app-container">
      <nav className="sidebar">
        <div className="logo">RealEstateFinder</div>
        <button className={activeTab === 'dashboard' ? 'active' : ''} onClick={() => setActiveTab('dashboard')}>
          <Home size={20} /> Dashboard
        </button>
        <button className={activeTab === 'searches' ? 'active' : ''} onClick={() => setActiveTab('searches')}>
          <Search size={20} /> Saved Searches
        </button>
        <button className={activeTab === 'trends' ? 'active' : ''} onClick={() => setActiveTab('trends')}>
          <BarChart2 size={20} /> Market Trends
        </button>
        <button className={activeTab === 'settings' ? 'active' : ''} onClick={() => setActiveTab('settings')}>
          <Settings size={20} /> Settings
        </button>
      </nav>
      
      <main className="main-content">
        <header>
          <h1>{activeTab.charAt(0).toUpperCase() + activeTab.slice(1)}</h1>
          <button className="add-btn"><Plus size={16} /> New Search</button>
        </header>
        
        <div className="content">
          {activeTab === 'dashboard' && (
            <div className="dashboard-grid">
              <div className="card">Recent Listings</div>
              <div className="card">Price Predictions (TimesFM)</div>
              <div className="card">AI Insights (Gemma)</div>
            </div>
          )}
          {activeTab === 'searches' && (
            <div className="searches-list">
              <div className="search-item card">
                <h3>Seattle Family Homes</h3>
                <p>Daily at 8:15 AM (Fuzzed)</p>
              </div>
            </div>
          )}
        </div>
      </main>
    </div>
  );
}

export default App;
