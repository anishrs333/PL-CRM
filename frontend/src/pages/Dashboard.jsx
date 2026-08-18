import React, { useState, useEffect } from 'react';
import api from '../api/axios';
import StatCard from '../components/StatCard';
import StatusBadge from '../components/StatusBadge';
import { Users, DollarSign, TrendingUp, CheckSquare, Calendar, UserPlus } from 'lucide-react';
import { Link } from 'react-router-dom';

const Dashboard = () => {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchDashboard = async () => {
      try {
        const res = await api.get('/reports/dashboard/');
        setData(res.data);
      } catch (err) {
        console.error("Dashboard error:", err);
      } finally {
        setLoading(false);
      }
    };
    fetchDashboard();
  }, []);

  if (loading) {
    return <div className="page-container">Loading executive dashboard metrics...</div>;
  }

  const kpis = data?.kpis || {};

  return (
    <div className="page-container">
      <div className="page-header">
        <div>
          <h1 className="page-title">Executive Dashboard</h1>
          <p className="page-subtitle">Real-time overview of leads, revenue pipeline, and sales activity</p>
        </div>
        <div style={{ display: 'flex', gap: '0.75rem' }}>
          <Link to="/leads" className="btn btn-primary">
            <UserPlus size={16} /> Add New Lead
          </Link>
        </div>
      </div>

      {/* KPI Cards Grid */}
      <div className="grid-4">
        <StatCard
          title="Total Leads"
          value={kpis.total_leads || 0}
          icon={Users}
          color="#2563eb"
          bg="#eff6ff"
        />
        <StatCard
          title="Pipeline Value"
          value={`$${(kpis.pipeline_value || 0).toLocaleString()}`}
          icon={TrendingUp}
          color="#7c3aed"
          bg="#f5f3ff"
        />
        <StatCard
          title="Closed Revenue"
          value={`$${(kpis.won_revenue || 0).toLocaleString()}`}
          icon={DollarSign}
          color="#16a34a"
          bg="#f0fdf4"
        />
        <StatCard
          title="Conversion Rate"
          value={`${kpis.conversion_rate || 0}%`}
          icon={CheckSquare}
          color="#ea580c"
          bg="#fff7ed"
        />
      </div>

      {/* Analytics & Tables Grid */}
      <div className="grid-2">
        <div className="card">
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1.25rem' }}>
            <h3 style={{ fontSize: '1.1rem', fontWeight: '700' }}>Recent Leads</h3>
            <Link to="/leads" style={{ fontSize: '0.85rem', color: '#2563eb', textDecoration: 'none', fontWeight: '600' }}>View All →</Link>
          </div>
          <div className="table-wrapper">
            <table className="data-table">
              <thead>
                <tr>
                  <th>Lead Name</th>
                  <th>Company</th>
                  <th>Status</th>
                  <th>Value</th>
                </tr>
              </thead>
              <tbody>
                {data?.recent_leads?.map((lead) => (
                  <tr key={lead.id}>
                    <td><b>{lead.name}</b></td>
                    <td>{lead.company || 'N/A'}</td>
                    <td><StatusBadge status={lead.status} /></td>
                    <td><b>${parseFloat(lead.expected_value).toLocaleString()}</b></td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>

        <div className="card">
          <h3 style={{ fontSize: '1.1rem', fontWeight: '700', marginBottom: '1.25rem' }}>Pipeline Stage Breakdown</h3>
          <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
            {Object.entries(data?.deals_by_stage || {}).map(([stage, info]) => (
              <div key={stage} style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '0.75rem', backgroundColor: '#f8fafc', borderRadius: '8px', border: '1px solid #e2e8f0' }}>
                <div>
                  <div style={{ fontSize: '0.85rem', fontWeight: '600', color: '#0f172a' }}>{stage}</div>
                  <div style={{ fontSize: '0.75rem', color: '#64748b' }}>{info.count} active deals</div>
                </div>
                <div style={{ fontWeight: '700', color: '#2563eb', fontSize: '0.95rem' }}>
                  ${info.amount.toLocaleString()}
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
