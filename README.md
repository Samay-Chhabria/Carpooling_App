# Commute.io

Commute.io is a mobile-first carpooling application that helps riders and drivers discover, offer, and manage shared rides. The project combines an Expo and React Native frontend with a FastAPI backend, JWT-based authentication, PostgreSQL persistence, and optional AI-assisted ride discovery.

## Overview

This repository contains a full-stack rideshare platform with:
- a React Native mobile app built with Expo Router
- a FastAPI backend for authentication, ride management, messaging, and AI-powered assistance
- PostgreSQL-backed persistence through SQLAlchemy

## Features

- Email and phone OTP authentication
- Driver and rider onboarding flows
- Profile setup with preferences and schedules
- Car registration for drivers
- Ride creation, search, request handling, and status tracking
- Ride history, ratings, and review workflows
- In-app messaging for trip coordination
- AI-assisted ride discovery via a Groq-compatible chat endpoint

## Tech Stack

### Frontend
- Expo
- React Native
- Expo Router
- React Navigation
- TypeScript

### Backend
- FastAPI
- Uvicorn
- SQLAlchemy
- Pydantic
- JWT authentication

### Database
- PostgreSQL

## Project Structure

```text
.
├── app/                  # Expo Router screens and navigation
├── assets/               # Static images and app assets
├── backend/              # FastAPI backend service
│   └── app/              # API routes, models, services, and DB logic
├── components/           # Reusable UI components
├── hooks/                # Custom React hooks
├── services/             # Shared API and mapping helpers
├── start-dev.sh          # Unix startup helper
├── start-dev.bat         # Windows startup helper
├── package.json          # Frontend dependencies and scripts
└── README.md             # Project documentation
```

## Prerequisites

- Node.js 18+ and npm
- Python 3.10+ (Python 3.12 was used in this workspace)
- PostgreSQL 14+ running locally

## Setup

### 1) Clone the repository

```bash
git clone <repository-url>
cd Car-Pooling-App
```

### 2) Set up the backend

```bash
cd backend
python -m venv .venv

# Linux/macOS
source .venv/bin/activate

# Windows
.venv\Scripts\activate

pip install -r requirements.txt
cp .env.example .env
```

Update the values in backend/.env before starting the server.

### 3) Set up the frontend

```bash
cd ..
npm install
```

## Environment Variables

Create a backend/.env file with values such as:

```env
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/commute_io
SECRET_KEY=change-me-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
GROQ_API_KEY=
MAILJET_API_KEY=
MAILJET_SECRET_KEY=
MAILJET_SENDER_EMAIL=no-reply@example.com
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=
SMTP_PASSWORD=
ALLOWED_HOSTS=["*"]
ENVIRONMENT=development
ULTRAMSG_TOKEN=
```

## Running the Project

### Backend

```bash
cd backend
source .venv/bin/activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Open:
- http://localhost:8000
- http://localhost:8000/docs

### Frontend

From the project root:

```bash
npm run dev
```

Expo will start a local development server and provide a QR code or local URL for testing.

## API Documentation

FastAPI automatically exposes interactive documentation at:
- /docs
- /openapi.json

The main API groups include authentication, users, rides, messages, cars, locations, and GenAI chat routes.

## Contributing

Contributions are welcome. Please open an issue or submit a pull request with a clear description of the change and any relevant testing notes.

## License

This project is licensed under the MIT License. See the LICENSE file for details.
