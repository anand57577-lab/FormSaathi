# FormSaathi Voice – Discover. Prepare. Apply.

**Your AI-powered companion for discovering and accessing government welfare schemes.**

FormSaathi Voice is a voice-first, AI-powered platform designed to help citizens discover government welfare schemes, understand eligibility requirements, prepare necessary documents, and navigate the application process with ease.

By supporting simple language interactions and a guided preparation workflow, FormSaathi aims to make government welfare schemes more accessible, especially for rural communities, women, senior citizens, and people with limited digital literacy.

---

## Problem Statement

Many citizens are unaware of government welfare schemes available to them. Even when they know about a scheme, they often struggle to:

- Find schemes relevant to their needs.
- Understand complex eligibility criteria.
- Identify the documents required.
- Track their application preparation.
- Navigate official government portals.

Language barriers and complicated application procedures make accessing government benefits difficult.

## Our Solution

FormSaathi provides a simple, voice-first experience that guides users through the scheme discovery and preparation journey.

Users can ask questions in supported languages, explore relevant schemes, understand requirements, track document readiness, and follow step-by-step preparation guidance.

**Our approach:**

**Speak → Understand → Discover → Check → Prepare → Proceed**

---

## Key Features

### 1. Voice-First AI Assistant
- Interact using voice or text.
- Support for English and Telugu.
- Speech-to-text and text-to-speech capabilities.
- Context-aware assistance for scheme-related questions.

### 2. Government Scheme Discovery
- Explore available government welfare schemes.
- Search and filter schemes by category and other supported criteria.
- View scheme descriptions, eligibility requirements, benefits, and application steps.

### 3. Scheme Details
- Understand scheme benefits and eligibility conditions.
- View required documents.
- Follow application instructions.
- Track schemes for future reference.

### 4. Benefit Readiness
- Track preparation progress for selected schemes.
- Identify missing documents and incomplete tasks.
- View a readiness score based on completed preparation activities.

*The readiness score represents application preparation progress. It does not guarantee eligibility, government approval, or benefit acceptance.*

### 5. Document Checklist
- View documents required for each scheme.
- Track document status.
- Identify pending requirements.
- Organize application preparation.

### 6. Preparation Roadmap
- Follow a step-by-step application preparation process.
- Mark completed tasks.
- Monitor overall progress.
- Access relevant next steps.

### 7. Personalized Dashboard
- View tracked schemes.
- Monitor preparation progress.
- Access recommended schemes.
- Quickly navigate to important actions.

---

## Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | React 19, TypeScript |
| Build Tool | Vite |
| Styling | Tailwind CSS |
| UI Icons | Lucide React |
| Routing | React Router |
| State Management | React Context API |
| Voice | Web Speech API |
| Backend | Python, FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Database Migrations | Alembic |
| Authentication | JWT |
| AI Integration | Configurable AI provider |
| API Communication | REST APIs |

*The backend and database technologies describe the planned implementation architecture. Update this section if the final repository uses a different configuration.*

---

## System Architecture

```text
             USER
               |
               v
       FormSaathi Frontend
        (React + TypeScript)
               |
        Voice / Text Input
               |
               v
         Backend API
            (FastAPI)
               |
       +-------+--------+
       |       |        |
       v       v        v
    Scheme  Readiness  AI Assistant
    Service  Engine    Service
       |       |        |
       +-------+--------+
               |
               v
          PostgreSQL
               |
               v
       Structured Scheme Data
```

---

## Application Modules

| Module | Description |
|---|---|
| Dashboard | Overview of schemes and preparation progress |
| Discover | Search and explore welfare schemes |
| Scheme Details | View benefits, eligibility, documents, and steps |
| Readiness | Track preparation status |
| Documents | Manage document checklist status |
| Preparation | Follow the application roadmap |
| Settings | Configure language, voice, and accessibility |
| AI Assistant | Get guidance through voice or text |

---

## Project Structure

```text
FormSaathi/
│
├── frontend/
│   ├── public/
│   └── src/
│       ├── components/
│       ├── pages/
│       ├── context/
│       ├── hooks/
│       ├── services/
│       ├── data/
│       ├── types/
│       └── App.tsx
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── main.py
│   │
│   ├── alembic/
│   ├── tests/
│   └── requirements.txt
│
├── .gitignore
└── README.md
```

*The structure above illustrates the intended organization. Adjust folder names to match the actual repository.*

---

## Getting Started

### Prerequisites

Make sure you have installed:

- Node.js (LTS version)
- npm
- Python 3.11 or compatible version
- PostgreSQL
- Git

### 1. Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd FormSaathi
```

### 2. Frontend Setup

```bash
cd frontend
npm install
```

Create a `.env` file inside the frontend directory:

```env
VITE_API_BASE_URL=YOUR_BACKEND_API_URL
```

Start the frontend:

```bash
npm run dev
```

Frontend development server:

```text
http://localhost:5173
```

### 3. Backend Setup

Open another terminal:

```bash
cd backend
```

Create and activate a virtual environment.

**Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS:**

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file inside the backend directory:

```env
APP_ENV=development
DATABASE_URL=YOUR_DATABASE_CONNECTION_STRING
JWT_SECRET_KEY=YOUR_SECRET_KEY
AI_API_KEY=YOUR_AI_PROVIDER_API_KEY
FRONTEND_ORIGIN=YOUR_FRONTEND_ORIGIN
```

Run database migrations:

```bash
alembic upgrade head
```

Start the backend:

```bash
uvicorn app.main:app --reload
```

Backend development server:

```text
http://localhost:8000
```

API documentation:

```text
http://localhost:8000/docs
```

*Use the actual environment variable names and commands defined in the repository. Never commit real API keys, passwords, database credentials, or secret values.*

---

## Core API Modules

The backend is organized around the following API capabilities:

| Module | Purpose |
|---|---|
| Authentication | User registration, login, and authentication |
| Schemes | Scheme listing, search, filtering, and details |
| Tracking | Track and manage selected schemes |
| Dashboard | Retrieve personalized dashboard information |
| Documents | Retrieve and update document checklist status |
| Readiness | Calculate application preparation progress |
| Preparation | Manage preparation tasks |
| Assistant | Provide scheme-related AI assistance |
| Profile | Manage user preferences and settings |

---

## Important Design Principles

- **Accessibility First:** Keep the experience simple and understandable.
- **Voice First:** Reduce dependence on complex forms and typing.
- **Reliable Information:** Use structured and traceable scheme information.
- **Transparent Guidance:** Clearly distinguish verified facts from general explanations.
- **Privacy Focused:** Avoid collecting unnecessary personal or sensitive information.
- **Deterministic Readiness:** Calculate preparation progress using defined requirements and task completion, not AI-generated scores.
- **User Control:** Guide users toward official government portals for application submission.

---

## Target Audience

- Rural and underserved communities.
- Women seeking government welfare benefits.
- Senior citizens.
- First-time smartphone users.
- Citizens with limited digital literacy.
- Individuals unfamiliar with government application procedures.

**Initial Focus:** Telangana, India.

---

## Future Enhancements

- Expand scheme coverage across Indian states.
- Add more regional languages.
- Integrate verified government scheme data sources.
- Improve AI-powered conversational guidance.
- Add accessible document-upload workflows with appropriate privacy safeguards.
- Provide application-status guidance where official integrations are available.
- Introduce personalized scheme recommendations.
- Improve accessibility for users with disabilities.

---

## Security and Privacy

FormSaathi is designed with privacy and responsible data handling in mind.

- Store credentials and secrets in environment variables.
- Never expose private API keys in frontend code.
- Use secure authentication and authorization in production.
- Avoid collecting Aadhaar numbers or other unnecessary sensitive information.
- Protect personal data through appropriate access controls.
- Use verified official sources for scheme information.

---

## Disclaimer

FormSaathi is an independent assistance platform and is not an official government website or government-affiliated service.

Scheme information is provided for guidance and awareness. Eligibility and benefit approval are determined by the respective government departments and authorities.

Users should verify the latest scheme details and submit applications through the relevant official government portals.

---

## Project Vision

**Making government welfare schemes easier to discover, understand, and access — one conversation at a time.**

### FormSaathi Voice
**Speak. Understand. Apply.**
