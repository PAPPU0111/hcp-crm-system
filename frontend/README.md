# AI-First HCP CRM System

An intelligent Healthcare Professional (HCP) interaction logging system powered by LangGraph and Groq's LLM. This system features an AI-controlled form that automatically populates based on natural language conversations.

## 🚀 Features

- **AI-Controlled Form**: All form fields are read-only and controlled by AI
- **Natural Language Processing**: Just describe your interaction naturally
- **5 Intelligent Tools**:
  1. Log Interaction - Extract structured data from natural language
  2. Edit Interaction - Update specific fields
  3. Clear Interaction - Reset all fields
  4. Suggest Follow-up - AI-powered recommendations
  5. Validate Interaction - Check completeness and consistency
- **LangGraph Orchestration**: Intelligent tool selection and execution
- **Real-time Updates**: Redux state management for instant UI updates
- **Beautiful UI**: Split-screen design with Google Inter font

## 🛠️ Tech Stack

### Backend
- FastAPI (Python)
- LangGraph (AI Orchestration)
- Groq API (gemma2-9b-it model)
- PostgreSQL (Database)
- SQLAlchemy (ORM)

### Frontend
- React.js
- Redux Toolkit
- Axios
- CSS3 with modern animations

## 📦 Installation

### Prerequisites
- Python 3.9+
- Node.js 16+
- PostgreSQL (or SQLite for development)
- Groq API Key

### Backend Setup

1. **Clone the repository**
```bash
git clone <repository-url>
cd ai-crm-hcp/backend