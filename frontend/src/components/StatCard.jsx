import React from 'react';

const StatCard = ({ title, value, icon: Icon, color = '#2563eb', bg = '#eff6ff' }) => {
  return (
    <div className="card stat-card">
      <div>
        <div className="stat-title">{title}</div>
        <div className="stat-value">{value}</div>
      </div>
      <div className="stat-icon-wrapper" style={{ backgroundColor: bg, color: color }}>
        {Icon && <Icon size={24} />}
      </div>
    </div>
  );
};

export default StatCard;
