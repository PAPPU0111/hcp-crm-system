import React, { useState, useRef, useEffect } from 'react';
import { useDispatch, useSelector } from 'react-redux';
import { updateInteraction, setLoading, setError, setLastAction } from '../features/interactionSlice';
import { sendChatMessage } from '../services/api';
import MessageBubble from './MessageBubble';

const ChatAssistant = () => {
  const [messages, setMessages] = useState([
    {
      text: "👋 Hello! I'm your AI assistant for HCP interactions. You can tell me about your meetings naturally, and I'll log everything automatically.\n\nTry saying:\n• 'Met with Dr. Smith today, discussed Product X efficacy, positive sentiment'\n• 'Change the sentiment to neutral'\n• 'Suggest follow-up actions'\n• 'Validate the interaction data'",
      isUser: false,
      timestamp: new Date().toLocaleTimeString()
    }
  ]);
  const [inputMessage, setInputMessage] = useState('');
  const [isTyping, setIsTyping] = useState(false);
  const messagesEndRef = useRef(null);
  const dispatch = useDispatch();
  const currentInteraction = useSelector((state) => state.interaction);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSendMessage = async () => {
    if (!inputMessage.trim()) return;

    const userMessage = {
      text: inputMessage,
      isUser: true,
      timestamp: new Date().toLocaleTimeString()
    };

    setMessages(prev => [...prev, userMessage]);
    setInputMessage('');
    setIsTyping(true);
    dispatch(setLoading(true));

    try {
      // Remove Redux-specific fields before sending to backend
      const { loading, error, lastAction, ...cleanInteraction } = currentInteraction;
      
      const response = await sendChatMessage(inputMessage, cleanInteraction);
      
      const aiMessage = {
        text: response.message,
        isUser: false,
        timestamp: new Date().toLocaleTimeString()
      };
      
      setMessages(prev => [...prev, aiMessage]);
      
      // Update Redux store with new interaction data
      dispatch(updateInteraction(response.updated_interaction));
      dispatch(setLastAction(response.action));
      dispatch(setError(null));
      
    } catch (error) {
      console.error('Chat error:', error);
      const errorMessage = {
        text: `❌ Error: ${error.response?.data?.detail || error.message}. Please check if the backend server is running.`,
        isUser: false,
        timestamp: new Date().toLocaleTimeString()
      };
      setMessages(prev => [...prev, errorMessage]);
      dispatch(setError(error.message));
    } finally {
      setIsTyping(false);
      dispatch(setLoading(false));
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSendMessage();
    }
  };

  const examplePrompts = [
    "Met with Dr. Smith, discussed Product X efficacy, positive sentiment, shared brochures",
    "Change sentiment to neutral and add Dr. Johnson as attendee",
    "Suggest follow-up actions",
    "Validate the interaction data",
    "Clear all fields"
  ];

  return (
    <div className="chat-assistant">
      <div className="chat-header">
        <h2>AI Assistant</h2>
        <p>Describe your interaction naturally - I'll handle the rest</p>
      </div>

      <div className="chat-messages">
        {messages.map((msg, idx) => (
          <MessageBubble
            key={idx}
            message={msg.text}
            isUser={msg.isUser}
            timestamp={msg.timestamp}
          />
        ))}
        {isTyping && (
          <div className="typing-indicator">
            <span>AI is thinking</span>
            <div className="typing-dots">
              <span>.</span><span>.</span><span>.</span>
            </div>
          </div>
        )}
        <div ref={messagesEndRef} />
      </div>

      <div className="chat-input-area">
        <div className="example-prompts">
          <span className="prompts-label">Try these examples:</span>
          <div className="prompts-buttons">
            {examplePrompts.map((prompt, idx) => (
              <button
                key={idx}
                className="prompt-button"
                onClick={() => setInputMessage(prompt)}
              >
                {prompt.length > 40 ? prompt.substring(0, 40) + '...' : prompt}
              </button>
            ))}
          </div>
        </div>
        
        <div className="input-container">
          <textarea
            value={inputMessage}
            onChange={(e) => setInputMessage(e.target.value)}
            onKeyPress={handleKeyPress}
            placeholder="Describe your interaction... (e.g., 'Met with Dr. Smith, discussed product X, positive sentiment')"
            rows="3"
          />
          <button 
            onClick={handleSendMessage}
            disabled={!inputMessage.trim() || isTyping}
            className="send-button"
          >
            Send
          </button>
        </div>
      </div>
    </div>
  );
};

export default ChatAssistant;