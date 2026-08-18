import React, { useState, useEffect } from 'react';
import api from '../api/axios';
import StatusBadge from '../components/StatusBadge';
import { CheckSquare, PhoneCall, Calendar } from 'lucide-react';

const TasksFollowups = () => {
  const [tasks, setTasks] = useState([]);
  const [followups, setFollowups] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const [taskRes, followRes] = await Promise.all([
          api.get('/tasks/'),
          api.get('/followups/')
        ]);
        setTasks(taskRes.data.results || taskRes.data);
        setFollowups(followRes.data.results || followRes.data);
      } catch (err) {
        console.error(err);
      } finally {
        setLoading(false);
      }
    };
    fetchData();
  }, []);

  return (
    <div className="page-container">
      <div className="page-header">
        <div>
          <h1 className="page-title">Tasks & Scheduled Follow-ups</h1>
          <p className="page-subtitle">Manage upcoming customer calls, meetings, and internal action items</p>
        </div>
      </div>

      <div className="grid-2">
        <div className="card">
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', marginBottom: '1.25rem' }}>
            <CheckSquare color="#2563eb" />
            <h3 style={{ fontSize: '1.1rem', fontWeight: '700' }}>Tasks Assigned</h3>
          </div>
          <div className="table-wrapper">
            <table className="data-table">
              <thead>
                <tr>
                  <th>Task Title</th>
                  <th>Priority</th>
                  <th>Status</th>
                </tr>
              </thead>
              <tbody>
                {tasks.map((t) => (
                  <tr key={t.id}>
                    <td><b>{t.title}</b></td>
                    <td><b>{t.priority}</b></td>
                    <td><StatusBadge status={t.status} /></td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>

        <div className="card">
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', marginBottom: '1.25rem' }}>
            <PhoneCall color="#7c3aed" />
            <h3 style={{ fontSize: '1.1rem', fontWeight: '700' }}>Follow-up Schedule</h3>
          </div>
          <div className="table-wrapper">
            <table className="data-table">
              <thead>
                <tr>
                  <th>Activity</th>
                  <th>Type</th>
                  <th>Status</th>
                </tr>
              </thead>
              <tbody>
                {followups.map((f) => (
                  <tr key={f.id}>
                    <td><b>{f.title}</b></td>
                    <td><span className="badge" style={{ bg: '#f1f5f9' }}>{f.type}</span></td>
                    <td><StatusBadge status={f.status} /></td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
  );
};

export default TasksFollowups;
