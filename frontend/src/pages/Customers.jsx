import React, { useState, useEffect } from 'react';
import api from '../api/axios';
import StatusBadge from '../components/StatusBadge';
import { Plus, Mail, Phone, MapPin, Building2 } from 'lucide-react';

const Customers = () => {
  const [customers, setCustomers] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchCustomers = async () => {
      try {
        const res = await api.get('/customers/');
        setCustomers(res.data.results || res.data);
      } catch (err) {
        console.error(err);
      } finally {
        setLoading(false);
      }
    };
    fetchCustomers();
  }, []);

  return (
    <div className="page-container">
      <div className="page-header">
        <div>
          <h1 className="page-title">Customer Accounts</h1>
          <p className="page-subtitle">Directory of active clients and enterprise accounts</p>
        </div>
      </div>

      <div className="table-wrapper">
        <table className="data-table">
          <thead>
            <tr>
              <th>Company Name</th>
              <th>Contact Person</th>
              <th>Contact Details</th>
              <th>Industry</th>
              <th>Location</th>
              <th>Status</th>
            </tr>
          </thead>
          <tbody>
            {customers.map((c) => (
              <tr key={c.id}>
                <td><b>{c.company_name}</b></td>
                <td>{c.contact_person}</td>
                <td>
                  <div style={{ fontSize: '0.8rem', color: '#475569' }}>
                    {c.email && <div><Mail size={12} /> {c.email}</div>}
                    {c.phone && <div><Phone size={12} /> {c.phone}</div>}
                  </div>
                </td>
                <td>{c.industry || 'General'}</td>
                <td>
                  <div style={{ fontSize: '0.8rem', color: '#64748b' }}>
                    <MapPin size={12} /> {c.city ? `${c.city}, ${c.country}` : c.country}
                  </div>
                </td>
                <td><StatusBadge status={c.status} /></td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
};

export default Customers;
