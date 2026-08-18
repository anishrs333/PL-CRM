import React, { useState, useEffect } from 'react';
import api from '../api/axios';
import { UserCheck, Shield } from 'lucide-react';

const Employees = () => {
  const [employees, setEmployees] = useState([]);

  useEffect(() => {
    const fetchEmployees = async () => {
      try {
        const res = await api.get('/employees/');
        setEmployees(res.data.results || res.data);
      } catch (err) {
        console.error(err);
      }
    };
    fetchEmployees();
  }, []);

  return (
    <div className="page-container">
      <div className="page-header">
        <div>
          <h1 className="page-title">Employee & Role Management</h1>
          <p className="page-subtitle">Manage system users, access roles, and sales representative accounts</p>
        </div>
      </div>

      <div className="table-wrapper">
        <table className="data-table">
          <thead>
            <tr>
              <th>Username</th>
              <th>Full Name</th>
              <th>Email</th>
              <th>Assigned Role</th>
              <th>Department</th>
              <th>Designation</th>
            </tr>
          </thead>
          <tbody>
            {employees.map((e) => (
              <tr key={e.id}>
                <td><b>{e.username}</b></td>
                <td>{e.first_name ? `${e.first_name} ${e.last_name}` : e.username}</td>
                <td>{e.email || 'N/A'}</td>
                <td>
                  <span className="badge" style={{ bg: e.role === 'ADMIN' ? '#fef2f2' : '#eff6ff', color: e.role === 'ADMIN' ? '#991b1b' : '#1d4ed8' }}>
                    <Shield size={12} style={{ marginRight: '4px' }} /> {e.role}
                  </span>
                </td>
                <td>{e.department || 'N/A'}</td>
                <td>{e.designation || 'N/A'}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
};

export default Employees;
