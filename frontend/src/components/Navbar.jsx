import React from 'react';
import { Search, Bell, ShieldCheck } from 'lucide-react';
import { useAuth } from '../context/AuthContext';

const Navbar = ({ searchTerm, setSearchTerm }) => {
  const { user } = useAuth();

  return (
    <header className="navbar">
      <div className="search-wrapper">
        <Search className="search-icon" />
        <input
          type="text"
          className="search-input"
          placeholder="Global search (Leads, Deals, Clients)..."
          value={searchTerm || ''}
          onChange={(e) => setSearchTerm && setSearchTerm(e.target.value)}
        />
      </div>

      <div style={{ display: 'flex', alignItems: 'center', gap: '1.25rem' }}>
        <button className="btn-secondary" style={{ padding: '0.45rem', borderRadius: '50%' }}>
          <Bell size={18} />
        </button>
        <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', fontSize: '0.85rem', color: '#475569' }}>
          <ShieldCheck size={16} color="#16a34a" />
          <span><b>Status:</b> Connected (PostgreSQL)</span>
        </div>
      </div>
    </header>
  );
};

export default Navbar;
