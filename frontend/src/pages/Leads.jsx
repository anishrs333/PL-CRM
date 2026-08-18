import React, { useState, useEffect } from 'react';
import api from '../api/axios';
import StatusBadge from '../components/StatusBadge';
import { Plus, CheckCircle, Mail, Phone, Building } from 'lucide-react';

const Leads = () => {
  const [leads, setLeads] = useState([]);
  const [loading, setLoading] = useState(true);
  const [showModal, setShowModal] = useState(false);
  const [formData, setFormData] = useState({
    name: '', company: '', email: '', phone: '', source: 'WEBSITE', status: 'NEW', priority: 'MEDIUM', expected_value: '0'
  });

  const fetchLeads = async () => {
    try {
      const res = await api.get('/leads/');
      setLeads(res.data.results || res.data);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchLeads();
  }, []);

  const handleCreate = async (e) => {
    e.preventDefault();
    try {
      await api.post('/leads/', formData);
      setShowModal(false);
      setFormData({ name: '', company: '', email: '', phone: '', source: 'WEBSITE', status: 'NEW', priority: 'MEDIUM', expected_value: '0' });
      fetchLeads();
    } catch (err) {
      alert("Error creating lead: " + JSON.stringify(err.response?.data || err.message));
    }
  };

  const handleConvert = async (id) => {
    if (window.confirm("Convert this Lead into an Active Customer account?")) {
      try {
        await api.post(`/leads/${id}/convert/`);
        alert("Lead converted to Customer successfully!");
        fetchLeads();
      } catch (err) {
        alert("Conversion failed: " + (err.response?.data?.error || err.message));
      }
    }
  };

  return (
    <div className="page-container">
      <div className="page-header">
        <div>
          <h1 className="page-title">Lead Management</h1>
          <p className="page-subtitle">Track, assign, and convert sales prospects</p>
        </div>
        <button onClick={() => setShowModal(true)} className="btn btn-primary">
          <Plus size={18} /> New Lead
        </button>
      </div>

      <div className="table-wrapper">
        <table className="data-table">
          <thead>
            <tr>
              <th>Lead / Contact</th>
              <th>Company</th>
              <th>Source</th>
              <th>Status</th>
              <th>Priority</th>
              <th>Value</th>
              <th>Action</th>
            </tr>
          </thead>
          <tbody>
            {leads.map((lead) => (
              <tr key={lead.id}>
                <td>
                  <div><b>{lead.name}</b></div>
                  <div style={{ fontSize: '0.75rem', color: '#64748b', display: 'flex', gap: '0.5rem', marginTop: '2px' }}>
                    {lead.email && <span><Mail size={12} /> {lead.email}</span>}
                    {lead.phone && <span><Phone size={12} /> {lead.phone}</span>}
                  </div>
                </td>
                <td>{lead.company || 'N/A'}</td>
                <td><span className="badge" style={{ bg: '#f1f5f9' }}>{lead.source}</span></td>
                <td><StatusBadge status={lead.status} /></td>
                <td><b>{lead.priority}</b></td>
                <td><b>${parseFloat(lead.expected_value).toLocaleString()}</b></td>
                <td>
                  {!lead.is_converted ? (
                    <button onClick={() => handleConvert(lead.id)} className="btn btn-secondary btn-sm">
                      <CheckCircle size={14} color="#16a34a" /> Convert
                    </button>
                  ) : (
                    <span style={{ fontSize: '0.75rem', color: '#16a34a', fontWeight: '700' }}>✓ Converted</span>
                  )}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {showModal && (
        <div className="modal-overlay">
          <div className="modal-content">
            <h3 style={{ fontSize: '1.25rem', fontWeight: '700', marginBottom: '1rem' }}>Create New Lead</h3>
            <form onSubmit={handleCreate}>
              <div className="form-group">
                <label className="form-label">Full Name</label>
                <input type="text" className="form-input" value={formData.name} onChange={(e) => setFormData({...formData, name: e.target.value})} required />
              </div>
              <div className="form-group">
                <label className="form-label">Company Name</label>
                <input type="text" className="form-input" value={formData.company} onChange={(e) => setFormData({...formData, company: e.target.value})} />
              </div>
              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '1rem' }}>
                <div className="form-group">
                  <label className="form-label">Email</label>
                  <input type="email" className="form-input" value={formData.email} onChange={(e) => setFormData({...formData, email: e.target.value})} />
                </div>
                <div className="form-group">
                  <label className="form-label">Phone</label>
                  <input type="text" className="form-input" value={formData.phone} onChange={(e) => setFormData({...formData, phone: e.target.value})} />
                </div>
              </div>
              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '1rem' }}>
                <div className="form-group">
                  <label className="form-label">Source</label>
                  <select className="form-select" value={formData.source} onChange={(e) => setFormData({...formData, source: e.target.value})}>
                    <option value="WEBSITE">Website</option>
                    <option value="REFERRAL">Referral</option>
                    <option value="COLD_CALL">Cold Call</option>
                    <option value="SOCIAL_MEDIA">Social Media</option>
                    <option value="PARTNER">Partner</option>
                  </select>
                </div>
                <div className="form-group">
                  <label className="form-label">Expected Value ($)</label>
                  <input type="number" className="form-input" value={formData.expected_value} onChange={(e) => setFormData({...formData, expected_value: e.target.value})} />
                </div>
              </div>
              <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '0.75rem', marginTop: '1.5rem' }}>
                <button type="button" onClick={() => setShowModal(false)} className="btn btn-secondary">Cancel</button>
                <button type="submit" className="btn btn-primary">Save Lead</button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
};

export default Leads;
