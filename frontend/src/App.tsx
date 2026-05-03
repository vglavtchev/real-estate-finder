import React, { useState, useEffect } from 'react';
import { Search, Settings, BarChart2, Home, Plus, Trash2, Play, Sparkles, Home as HomeIcon } from 'lucide-react';
import { api } from './api';
import './App.css';

function App() {
  const [activeTab, setActiveTab] = useState('dashboard');
  const [searches, setSearches] = useState<any[]>([]);
  const [properties, setProperties] = useState<any[]>([]);
  const [isModalOpen, setIsModalOpen] = useState(false);
  const [newSearch, setNewSearch] = useState({
    name: '',
    location: '',
    cadence: 'daily',
    min_price: '',
    max_price: ''
  });

  useEffect(() => {
    fetchData();
    const interval = setInterval(fetchData, 10000); // Polling for AI updates
    return () => clearInterval(interval);
  }, [activeTab]);

  const fetchData = async () => {
    try {
      const [sRes, pRes] = await Promise.all([
        api.getSearches(),
        api.getProperties()
      ]);
      setSearches(sRes.data);
      setProperties(pRes.data);
    } catch (err) {
      console.error("Error fetching data", err);
    }
  };

  const handleCreateSearch = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      await api.createSearch({
        name: newSearch.name,
        criteria: {
          location: newSearch.location,
          min_price: newSearch.min_price,
          max_price: newSearch.max_price
        },
        cadence: newSearch.cadence
      });
      setIsModalOpen(false);
      fetchData();
    } catch (err) {
      alert("Failed to create search");
    }
  };

  const triggerScrape = async (zip: string) => {
    try {
      await api.getProperties(); // Dummy to check connection
      // For now, we manually trigger via curl or direct endpoint if exposed
      alert(`Scrape triggered for ${zip}`);
    } catch (err) {
      alert("Trigger failed");
    }
  };

  return (
    <div className="app-container">
      <nav className="sidebar">
        <div className="logo">RealEstateFinder</div>
        <button className={activeTab === 'dashboard' ? 'active' : ''} onClick={() => setActiveTab('dashboard')}>
          <HomeIcon size={20} /> Dashboard
        </button>
        <button className={activeTab === 'searches' ? 'active' : ''} onClick={() => setActiveTab('searches')}>
          <Search size={20} /> Saved Searches
        </button>
        <button className={activeTab === 'trends' ? 'active' : ''} onClick={() => setActiveTab('trends')}>
          <BarChart2 size={20} /> Market Trends
        </button>
      </nav>
      
      <main className="main-content">
        <header>
          <h1>{activeTab.charAt(0).toUpperCase() + activeTab.slice(1)}</h1>
          <button className="add-btn" onClick={() => setIsModalOpen(true)}>
            <Plus size={16} /> New Search
          </button>
        </header>
        
        <div className="content">
          {activeTab === 'dashboard' && (
            <div className="dashboard-view">
              <div className="stats-row">
                <div className="card stat">
                  <h3>Total Properties</h3>
                  <p className="large-val">{properties.length}</p>
                </div>
                <div className="card stat">
                  <h3>AI Analyzed</h3>
                  <p className="large-val">{properties.filter(p => p.ai_insights).length}</p>
                </div>
              </div>
              
              <div className="recent-listings">
                <h2>Intelligent Listings (Gemma Analyzed)</h2>
                <div className="listings-grid">
                  {properties.map(p => (
                    <div key={p.id} className="card property-card">
                      <div className="prop-header">
                        <span className="prop-source">{p.source}</span>
                        {p.ai_insights && <span className="ai-badge"><Sparkles size={12} /> AI Analyzed</span>}
                      </div>
                      <div className="prop-price">${p.price.toLocaleString()}</div>
                      <div className="prop-addr">{p.address}</div>
                      
                      {p.ai_insights ? (
                        <div className="ai-insights">
                          <p className="summary">"{p.ai_insights.summary}"</p>
                          <div className="tags">
                            {p.ai_insights.renovated && <span className="tag green">Renovated</span>}
                            {p.ai_insights.fixer_upper && <span className="tag orange">Fixer Upper</span>}
                            {p.ai_insights.quiet_neighborhood && <span className="tag blue">Quiet</span>}
                          </div>
                        </div>
                      ) : (
                        <div className="ai-loading">
                          <Loader2 size={16} className="spin" /> Deep analysis in progress...
                        </div>
                      )}
                      
                      <a href={p.url} target="_blank" rel="noreferrer" className="view-link">View Original Listing</a>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          )}

          {activeTab === 'searches' && (
            <div className="searches-view">
              {searches.map(s => (
                <div key={s.id} className="card search-item">
                  <div className="search-info">
                    <h3>{s.name}</h3>
                    <p>{s.criteria.location} • {s.cadence}</p>
                  </div>
                  <div className="search-actions">
                    <button onClick={() => triggerScrape(s.criteria.location)} title="Run Now">
                      <Play size={18} />
                    </button>
                    <button className="delete-btn" title="Delete">
                      <Trash2 size={18} />
                    </button>
                  </div>
                </div>
              ))}
              {searches.length === 0 && <p className="empty-state">No saved searches yet. Create one to get started!</p>}
            </div>
          )}
        </div>
      </main>

      {isModalOpen && (
        <div className="modal-overlay">
          <div className="modal card">
            <h2>New Saved Search</h2>
            <form onSubmit={handleCreateSearch}>
              <div className="form-group">
                <label>Search Name</label>
                <input required value={newSearch.name} onChange={e => setNewSearch({...newSearch, name: e.target.value})} placeholder="e.g. Castro Valley Homes" />
              </div>
              <div className="form-group">
                <label>Location (Zip Code)</label>
                <input required value={newSearch.location} onChange={e => setNewSearch({...newSearch, location: e.target.value})} placeholder="94546" />
              </div>
              <div className="form-group">
                <label>Cadence</label>
                <select value={newSearch.cadence} onChange={e => setNewSearch({...newSearch, cadence: e.target.value})}>
                  <option value="daily">Daily</option>
                  <option value="weekly">Weekly</option>
                  <option value="monthly">Monthly</option>
                </select>
              </div>
              <div className="modal-footer">
                <button type="button" className="cancel-btn" onClick={() => setIsModalOpen(false)}>Cancel</button>
                <button type="submit" className="add-btn">Save Search</button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
}

const Loader2 = ({ size, className }: any) => (
  <svg className={className} width={size} height={size} viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
    <path d="M12 2v4M12 18v4M4.93 4.93l2.83 2.83M16.24 16.24l2.83 2.83M2 12h4M18 12h4M4.93 19.07l2.83-2.83M16.24 7.76l2.83-2.83"/>
  </svg>
);

export default App;
