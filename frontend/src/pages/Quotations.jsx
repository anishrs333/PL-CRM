import React, { useState, useEffect } from 'react';
import api from '../api/axios';
import StatusBadge from '../components/StatusBadge';
import { Plus, Download, FileText, Calendar } from 'lucide-react';

const Quotations = () => {
  const [quotations, setQuotations] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchQuotations = async () => {
      try {
        const res = await api.get('/quotations/');
        setQuotations(res.data.results || res.data);
      } catch (err) {
        console.error(err);
      } finally {
        setLoading(false);
      }
    };
    fetchQuotations();
  }, []);

  const handleDownloadPDF = async (id, quoteNumber) => {
    try {
      const response = await api.get(`/quotations/${id}/pdf/`, {
        responseType: 'blob'
      });
      const blob = new Blob([response.data], { type: 'application/pdf' });
      const url = window.URL.createObjectURL(blob);
      const link = document.createElement('a');
      link.href = url;
      link.setAttribute('download', `Quotation_${quoteNumber}.pdf`);
      document.body.appendChild(link);
      link.click();
      link.remove();
    } catch (err) {
      alert("Failed to download PDF quote: " + err.message);
    }
  };

  return (
    <div className="page-container">
      <div className="page-header">
        <div>
          <h1 className="page-title">Commercial Quotations</h1>
          <p className="page-subtitle">Generate, manage, and export official PDF proposals with tax calculations</p>
        </div>
      </div>

      <div className="table-wrapper">
        <table className="data-table">
          <thead>
            <tr>
              <th>Quote #</th>
              <th>Customer</th>
              <th>Valid Until</th>
              <th>Status</th>
              <th>Subtotal</th>
              <th>GST Tax</th>
              <th>Total Amount</th>
              <th>Export PDF</th>
            </tr>
          </thead>
          <tbody>
            {quotations.map((q) => (
              <tr key={q.id}>
                <td><b>{q.quote_number}</b> (v{q.version})</td>
                <td>{q.customer_detail?.company_name || 'N/A'}</td>
                <td>{q.valid_until}</td>
                <td><StatusBadge status={q.status} /></td>
                <td>${parseFloat(q.subtotal).toLocaleString()}</td>
                <td>${parseFloat(q.tax_amount).toLocaleString()}</td>
                <td><b style={{ color: '#16a34a', fontSize: '0.95rem' }}>${parseFloat(q.total_amount).toLocaleString()}</b></td>
                <td>
                  <button
                    onClick={() => handleDownloadPDF(q.id, q.quote_number)}
                    className="btn btn-secondary btn-sm"
                    style={{ gap: '0.35rem' }}
                  >
                    <Download size={14} color="#2563eb" /> PDF
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
};

export default Quotations;
