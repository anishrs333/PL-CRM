import React, { useState } from 'react';
import { BrowserRouter, Routes, Route, Navigate, Outlet } from 'react-router-dom';
import { AuthProvider, useAuth } from './context/AuthContext';
import Sidebar from './components/Sidebar';
import Navbar from './components/Navbar';

import Login from './pages/Login';
import Dashboard from './pages/Dashboard';
import Leads from './pages/Leads';
import Customers from './pages/Customers';
import SalesPipeline from './pages/SalesPipeline';
import Quotations from './pages/Quotations';
import TasksFollowups from './pages/TasksFollowups';
import Products from './pages/Products';
import Employees from './pages/Employees';

const ProtectedLayout = () => {
  const { user, loading } = useAuth();
  const [searchTerm, setSearchTerm] = useState('');

  if (loading) {
    return <div style={{ display: 'flex', height: '100vh', alignItems: 'center', justifyContent: 'center', fontWeight: '600' }}>Loading CRM Enterprise...</div>;
  }

  if (!user) {
    return <Navigate to="/login" replace />;
  }

  return (
    <div className="app-container">
      <Sidebar />
      <div className="main-content">
        <Navbar searchTerm={searchTerm} setSearchTerm={setSearchTerm} />
        <Outlet />
      </div>
    </div>
  );
};

function App() {
  return (
    <AuthProvider>
      <BrowserRouter>
        <Routes>
          <Route path="/login" element={<Login />} />
          <Route path="/" element={<ProtectedLayout />}>
            <Route index element={<Dashboard />} />
            <Route path="leads" element={<Leads />} />
            <Route path="customers" element={<Customers />} />
            <Route path="sales" element={<SalesPipeline />} />
            <Route path="followups" element={<TasksFollowups />} />
            <Route path="quotations" element={<Quotations />} />
            <Route path="products" element={<Products />} />
            <Route path="tasks" element={<TasksFollowups />} />
            <Route path="employees" element={<Employees />} />
          </Route>
          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </BrowserRouter>
    </AuthProvider>
  );
}

export default App;
