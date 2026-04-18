import React from 'react';
import InteractionForm from '../components/InteractionForm';
import ChatAssistant from '../components/ChatAssistant';

const Dashboard = () => {
  return (
    <div className="dashboard">
      <div className="left-panel">
        <InteractionForm />
      </div>
      <div className="right-panel">
        <ChatAssistant />
      </div>
    </div>
  );
};

export default Dashboard;