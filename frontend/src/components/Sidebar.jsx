import React from 'react';
import { NavLink } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { 
  LayoutDashboard, 
  Users, 
  Building2, 
  TrendingUp, 
  CalendarCheck, 
  FileText, 
  Package, 
  CheckSquare, 
  UserCheck, 
  LogOut 
} from 'lucide-react';

const Sidebar = () => {
  const { user, logout } = useAuth();

  const navItems = [
    { label: 'Dashboard', path: '/', icon: LayoutDashboard },
    { label: 'Leads', path: '/leads', icon: Users },
    { label: 'Customers', path: '/customers', icon: Building2 },
    { label: 'Sales Pipeline', path: '/sales', icon: TrendingUp },
    { label: 'Follow-ups', path: '/followups', icon: CalendarCheck },
    { label: 'Quotations', path: '/quotations', icon: FileText },
    { label: 'Products & Services', path: '/products', icon: Package },
    { label: 'Tasks', path: '/tasks', icon: CheckSquare },
  ];

  if (user?.role === 'ADMIN') {
    navItems.push({ label: 'Employees & Roles', path: '/employees', icon: UserCheck });
  }

  return (
    <aside className="sidebar">
      <div className="sidebar-header">
        <div className="sidebar-brand-icon">C</div>
        <div className="sidebar-brand-title">CRM Enterprise</div>
      </div>

      <nav className="sidebar-nav">
        {navItems.map((item) => {
          const Icon = item.icon;
          return (
            <NavLink
              key={item.path}
              to={item.path}
              className={({ isActive }) => `nav-item ${isActive ? 'active' : ''}`}
              end={item.path === '/'}
            >
              <Icon size={18} />
              <span>{item.label}</span>
            </NavLink>
          );
        })}
      </nav>

      {user && (
        <div className="sidebar-user-footer">
          <div className="user-profile-info">
            <div className="user-avatar">
              {(user.first_name?.[0] || user.username?.[0] || 'U').toUpperCase()}
            </div>
            <div>
              <div className="user-name">{user.first_name ? `${user.first_name} ${user.last_name}` : user.username}</div>
              <div className="user-role-badge">{user.role}</div>
            </div>
          </div>
          <button onClick={logout} className="btn-logout" title="Sign Out">
            <LogOut size={18} />
          </button>
        </div>
      )}
    </aside>
  );
};

export default Sidebar;
