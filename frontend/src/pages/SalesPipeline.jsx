import React, { useState, useEffect } from 'react';
import api from '../api/axios';
import StatusBadge from '../components/StatusBadge';
import { Plus, DollarSign, Calendar, TrendingUp } from 'lucide-react';

const SalesPipeline = () => {
  const [opportunities, setOpportunities] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchOpps = async () => {
      try {
        const res = await api.get('/sales/');
        setOpportunities(res.data.results || res.data);
      } catch (err) {
        console.error(err);
      } finally {
        setLoading(false);
      }
    };
    fetchOpps();
  }, []);

  const stages = [
    'PROSPECTING', 'QUALIFICATION', 'PROPOSAL', 'NEGOTIATION', 'CLOSED_WON', 'CLOSED_LOST'
  ];

  return (
    <div className="page-container">
      <div className="page-header">
        <div>
          <h1 className="page-title">Sales Pipeline & Opportunities</h1>
          <p className="page-subtitle">Track deal stages, probability, and revenue projections</p>
        </div>
      </div>

      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(280px, 1fr))', gap: '1.25rem' }}>
        {stages.map((stage) => {
          const stageDeals = opportunities.filter((o) => o.stage === stage);
          const stageTotal = stageDeals.reduce((acc, curr) => acc + parseFloat(curr.amount || 0), 0);

          return (
            <div key={stage} style={{ backgroundColor: '#ffffff', borderRadius: '12px', border: '1px solid #e2e8f0', padding: '1rem', boxShadow: '0 1px 3px rgba(0,0,0,0.05)' }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '0.85rem', paddingBottom: '0.5rem', borderBottom: '2px solid #2563eb' }}>
                <span style={{ fontSize: '0.8rem', fontWeight: '700', color: '#0f172a', textTransform: 'uppercase' }}>{stage.replace('_', ' ')}</span>
                <span style={{ fontSize: '0.75rem', fontWeight: '700', backgroundColor: '#eff6ff', color: '#2563eb', padding: '0.2rem 0.5rem', borderRadius: '12px' }}>
                  ${stageTotal.toLocaleString()}
                </span>
              </div>

              <div style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem', minHeight: '120px' }}>
                {stageDeals.map((deal) => (
                  <div key={deal.id} style={{ backgroundColor: '#f8fafc', padding: '0.85rem', borderRadius: '8px', border: '1px solid #cbd5e1' }}>
                    <div style={{ fontWeight: '700', fontSize: '0.9rem', color: '#0f172a' }}>{deal.title}</div>
                    <div style={{ fontSize: '0.75rem', color: '#64748b', marginTop: '0.25rem' }}>
                      {deal.customer_detail?.company_name || 'Customer'}
                    </div>
                    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginTop: '0.75rem', paddingTop: '0.5rem', borderTop: '1px solid #e2e8f0' }}>
                      <span style={{ fontWeight: '800', color: '#16a34a', fontSize: '0.9rem' }}>${parseFloat(deal.amount).toLocaleString()}</span>
                      <span style={{ fontSize: '0.7rem', color: '#7c3aed', fontWeight: '700' }}>{deal.probability}% win prob</span>
                    </div>
                  </div>
                ))}
                {stageDeals.length === 0 && (
                  <div style={{ fontSize: '0.8rem', color: '#94a3b8', textAlign: 'center', paddingTop: '1.5rem' }}>No deals in this stage</div>
                )}
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
};

export default SalesPipeline;
