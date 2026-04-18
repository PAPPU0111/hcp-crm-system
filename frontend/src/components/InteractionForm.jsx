import React from 'react';
import { useSelector } from 'react-redux';

const InteractionForm = () => {
  const interaction = useSelector((state) => state.interaction);

  const renderField = (label, value, type = 'text') => {
    let displayValue = value;
    if (Array.isArray(value)) {
      displayValue = value.length > 0 ? value.join(', ') : '—';
    } else if (!value || value === '') {
      displayValue = '—';
    }
    
    return (
      <div className="form-field">
        <label className="field-label">{label}</label>
        <div className="field-value">
          {type === 'sentiment' && displayValue !== '—' ? (
            <span className={`sentiment-badge sentiment-${displayValue.toLowerCase()}`}>
              {displayValue}
            </span>
          ) : (
            displayValue
          )}
        </div>
      </div>
    );
  };

  return (
    <div className="interaction-form">
      <div className="form-header">
        <h2>HCP Interaction Details</h2>
        <p className="form-note">✧ AI-controlled form - Updates automatically</p>
      </div>
      
      <div className="form-content">
        <div className="form-section">
          <h3>Basic Information</h3>
          {renderField('HCP Name', interaction.hcp_name)}
          {renderField('Interaction Type', interaction.interaction_type)}
          <div className="form-row">
            {renderField('Date', interaction.date)}
            {renderField('Time', interaction.time)}
          </div>
          {renderField('Attendees', interaction.attendees)}
        </div>

        <div className="form-section">
          <h3>Interaction Details</h3>
          {renderField('Topics Discussed', interaction.topics_discussed)}
          {renderField('Materials Shared', interaction.materials_shared)}
          {renderField('Samples Distributed', interaction.samples_distributed)}
          {renderField('Sentiment', interaction.sentiment, 'sentiment')}
        </div>

        <div className="form-section">
          <h3>Outcomes & Actions</h3>
          {renderField('Outcomes', interaction.outcomes)}
          {renderField('Follow-up Actions', interaction.follow_up_actions)}
        </div>
      </div>

      {interaction.lastAction && (
        <div className="form-footer">
          <div className="last-action">
            Last action: {interaction.lastAction}
          </div>
        </div>
      )}
    </div>
  );
};

export default InteractionForm;