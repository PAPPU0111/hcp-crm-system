# 🤖 AI-First HCP CRM System

An intelligent Healthcare Professional (HCP) interaction logging system powered by LangGraph and Groq's LLM. This system features an AI-controlled form that automatically populates based on natural language conversations.

## 🚀 Features

- **AI-Controlled Form**: All form fields are read-only and controlled by AI
- **Natural Language Processing**: Just describe your interaction naturally
- **5 Intelligent Tools**:
  1. **Log Interaction** - Extract structured data from natural language
  2. **Edit Interaction** - Update specific fields with simple commands
  3. **Clear Interaction** - Reset all form fields
  4. **Suggest Follow-up** - AI-powered recommendations
  5. **Validate Interaction** - Check completeness and consistency
- **LangGraph Orchestration**: Intelligent tool selection and execution
- **Real-time Updates**: Redux state management for instant UI updates
- **Beautiful UI**: Split-screen design with Google Inter font

## 🛠️ Tech Stack

### Backend
- FastAPI (Python)
- LangGraph (AI Orchestration)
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
- PostgreSQL 15+
- Git

### Backend Setup

```bash
# Clone repository
git clone https://github.com/yourusername/hcp-crm-system.git
cd hcp-crm-system/backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your credentials

# Initialize database
python -c "from app.db.init_db import init_database; init_database()"

# Run backend server
uvicorn app.main:app --reload --port 8000