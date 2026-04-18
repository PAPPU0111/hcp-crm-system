import React from 'react';

const MessageBubble = ({ message, isUser, timestamp }) => {
  return (
    <div className={`message-bubble ${isUser ? 'user-message' : 'ai-message'}`}>
      <div className="message-header">
        <span className="message-sender">{isUser ? 'You' : 'AI Assistant'}</span>
        <span className="message-time">{timestamp}</span>
      </div>
      <div className="message-content">
        {message}
      </div>
    </div>
  );
};

export default MessageBubble;