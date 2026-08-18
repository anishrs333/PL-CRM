import React from 'react';

const StatusBadge = ({ status }) => {
  const getStyle = (s) => {
    switch (s?.toUpperCase()) {
      case 'NEW':
      case 'PROSPECTING':
      case 'DRAFT':
        return { bg: '#dbeafe', fg: '#1e40af' };
      case 'QUALIFIED':
      case 'ACCEPTED':
      case 'CLOSED_WON':
      case 'ACTIVE':
      case 'COMPLETED':
        return { bg: '#dcfce7', fg: '#166534' };
      case 'CONTACTED':
      case 'NEGOTIATION':
      case 'SENT':
      case 'IN_PROGRESS':
      case 'PENDING':
        return { bg: '#fef9c3', fg: '#854d0e' };
      case 'LOST':
      case 'REJECTED':
      case 'CLOSED_LOST':
      case 'CANCELLED':
        return { bg: '#fee2e2', fg: '#991b1b' };
      default:
        return { bg: '#f1f5f9', fg: '#475569' };
    }
  };

  const style = getStyle(status);

  return (
    <span className="badge" style={{ backgroundColor: style.bg, color: style.fg }}>
      {status || 'N/A'}
    </span>
  );
};

export default StatusBadge;
