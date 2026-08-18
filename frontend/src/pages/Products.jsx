import React, { useState, useEffect } from 'react';
import api from '../api/axios';
import { Package, Plus } from 'lucide-react';

const Products = () => {
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchProducts = async () => {
      try {
        const res = await api.get('/products/');
        setProducts(res.data.results || res.data);
      } catch (err) {
        console.error(err);
      } finally {
        setLoading(false);
      }
    };
    fetchProducts();
  }, []);

  return (
    <div className="page-container">
      <div className="page-header">
        <div>
          <h1 className="page-title">Product & Service Catalog</h1>
          <p className="page-subtitle">Manage offering portfolio, pricing, and GST tax percentages</p>
        </div>
      </div>

      <div className="table-wrapper">
        <table className="data-table">
          <thead>
            <tr>
              <th>SKU / Code</th>
              <th>Product / Service Name</th>
              <th>Category</th>
              <th>Unit Price</th>
              <th>Tax (GST %)</th>
              <th>Status</th>
            </tr>
          </thead>
          <tbody>
            {products.map((p) => (
              <tr key={p.id}>
                <td><code>{p.sku}</code></td>
                <td><b>{p.name}</b></td>
                <td><span className="badge" style={{ bg: '#eff6ff', color: '#2563eb' }}>{p.category}</span></td>
                <td><b>${parseFloat(p.unit_price).toLocaleString()}</b></td>
                <td><b>{p.tax_percentage}%</b></td>
                <td>
                  <span className="badge" style={{ bg: p.is_active ? '#dcfce7' : '#fee2e2', color: p.is_active ? '#166534' : '#991b1b' }}>
                    {p.is_active ? 'Active' : 'Inactive'}
                  </span>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
};

export default Products;
