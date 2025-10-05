# 🌌 SkyFort: Low Earth Orbit (LEO) Sustainability Platform

[](https://www.python.org/downloads/)
[](https://flask.palletsprojects.com/)
[](https://www.google.com/search?q=LICENSE)

Backend server for **SkyFort**, a platform designed to evaluate and visualize the orbital footprint of commercial missions in Low Earth Orbit (LEO). It provides a sustainable business model by promoting responsible space operations through data-driven insights and AI-generated recommendations.

The server is built on a modular **Flask** API optimized for rapid development and scalability.

It includes:

  * Secure user and company management with JWT authentication.
  * Orbital sustainability score calculation based on key mission parameters.
  * AI-powered recommendations for mission improvement.
  * Dynamic search and pagination for mission and user data.
  * Aggregated dashboard analytics to visualize industry trends.

-----

## 📑 Index

1.  [Architecture](https://www.google.com/search?q=%23-architecture)
2.  [Prerequisites](https://www.google.com/search?q=%23-prerequisites)
3.  [Installation](https://www.google.com/search?q=%23-installation)
4.  [Usage](https://www.google.com/search?q=%23-usage)
5.  [Configuration](https://www.google.com/search?q=%23-configuration)
6.  [Project Structure](https://www.google.com/search?q=%23-project-structure)
7.  [API Endpoints](https://www.google.com/search?q=%23-api-endpoints)
      * [7.1. Authentication](https://www.google.com/search?q=%2371-authentication-auth)
      * [7.2. User Administration](https://www.google.com/search?q=%2372-user-administration-users)
      * [7.3. Missions](https://www.google.com/search?q=%2373-missions-missions)
      * [7.4. Dashboard](https://www.google.com/search?q=%2374-dashboard-dashboard)
8.  [Testing](https://www.google.com/search?q=%23-testing)
9.  [Roadmap](https://www.google.com/search?q=%23-roadmap)
10. [License](https://www.google.com/search?q=%23-license)

-----

## Architecture

  * **Language:** Python 3.11+
  * **Framework:** Flask (WSGI)
  * **Database:** SQLite (SQLAlchemy ORM)
  * **Authentication:** JWT
  * **AI:** Google Gemini API
  * **Pattern:** Modular and Feature-Based

The architecture is built on a **clean, layered approach**, separating business logic, models, and routes into distinct modules. This ensures high code coherence, maintainability, and allows for seamless feature additions.

-----

## Prerequisites

  * Python **3.11+**
  * `pip` up to date
  * A **Gemini API Key** from Google's AI Studio.

-----

## Installation

### 1\. Clone the Repository

```bash
git https://github.com/azsoftcrdev/skyfort-backend.git
cd skyfort-backend
```

### 2\. Create a Virtual Environment

```bash
python3.11 -m venv venv
source venv/bin/activate    # Linux/Mac
.\venv\Scripts\activate     # Windows
```

### 3\. Install Dependencies

All required dependencies are listed in `requirements.txt`.

```bash
pip install -r requirements.txt
```

### 4\. Configure Environment Variables

Create a `.env` file in the root directory. **Do not commit this file to Git.**

```dotenv
SECRET_KEY=your_super_secret_application_key
DATABASE_URL=sqlite:///project.db
LLM_API_KEY=your_gemini_api_key
JWT_SECRET_KEY=your_jwt_secret_key
```

### 5\. Initialize the Database

Run the script to create the SQLite database file (`project.db`) and all necessary tables.

```bash
python create_db.py
```

-----

## Usage

To start the development server, ensure your virtual environment is active, then run the `app.py` script:

```bash
python app.py
```

The server will be available at:
👉 `http://127.0.0.1:5000`

-----

## Configuration

Environment variables (`.env`):

| Variable | Description | Default |
|---|---|---|
| `SECRET_KEY` | Flask application secret key. | `super-secret-key-fallback` |
| `DATABASE_URL` | Database connection URI. | `sqlite:///project.db` |
| `LLM_API_KEY` | API key for the Gemini model. | `None` |
| `JWT_SECRET_KEY` | Secret key for signing JWTs. | `jwt-secret-key-fallback` |

-----

## Project Structure

The project is organized into self-contained modules, each handling a specific feature.

```bash
skyfort-backend/
├── core/
│   ├── config.py             # App settings and env variables
│   └── database.py           # Database connection and session management
├── features/
│   ├── auth/                 # User registration and login
│   ├── users/                # User administration and search
│   ├── company/              # Company profile management
│   ├── missions/             # Mission calculations and data storage
│   └── dashboard/            # Aggregated data for the dashboard
├── shared/
│   └── middlewares.py        # JWT authentication middleware
├── app.py                    # Main application entry point
├── create_db.py              # Script for initial database setup
├── requirements.txt
├── .env.example
└── README.md
```

-----

## API Endpoints

All endpoints are protected by **JWT authentication**. A valid token must be included in the `Authorization` header as `Bearer <token>`.

### 7.1. Authentication (`/auth`)

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/auth/register` | Registers a new user and company. |
| `POST` | `/auth/login` | Authenticates a user and returns a JWT. |

### 7.2. User Administration (`/users`)

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/users/me` | Retrieves the authenticated user's profile. |
| `GET` | `/users/search` | Dynamic search with pagination. |
| `GET` | `/users/exact` | Exact search by a unique identifier. |
| `PUT` | `/users/{user_id}` | Updates a user's profile. |
| `DELETE`| `/users/{user_id}`| Deletes a user. |

### 7.3. Missions (`/missions`)

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/missions/calculate` | Calculates sustainability metrics and saves a new mission. |
| `GET` | `/missions/search` | Dynamic mission search with pagination. |
| `GET` | `/missions/company_missions` | Retrieves all missions for the authenticated user's company. |
| `GET` | `/missions/{mission_id}`| Retrieves a specific mission's data. |

### 7.4. Dashboard (`/dashboard`)

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/dashboard/` | Provides aggregated data and summary statistics for the main dashboard. |

-----

## Testing

To run unit tests (if implemented):

```bash
pip install pytest
pytest
```

-----

## Roadmap

  * [ ] Implement a more complex orbital mechanics model for a more precise sustainability score.
  * [ ] Implement a soft delete in every table, with status.
  * [ ] Integrate a live data feed for orbital debris and active satellites.
  * [ ] Develop an interactive orbital visualization tool for the frontend.
  * [ ] Implement user roles and permissions (e.g., admin, team member).
  * [ ] Build a public-facing API for aggregated sustainability data.

-----

## License

Licensed under the MIT License. Copyright © 2024 SkyFort Team.