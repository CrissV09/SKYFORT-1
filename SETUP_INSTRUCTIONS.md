# SkyFort Setup Instructions

This project consists of a Flask backend and a React frontend for the SkyFort orbital monitoring platform.

## Backend Setup

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure environment variables:**
   Create a `.env` file in the `backend_orbital` directory (or use the existing one at project root):
   ```
   SECRET_KEY=your_secret_key
   DATABASE_URL=sqlite:///project.db
   LLM_API_KEY=your_gemini_api_key
   JWT_SECRET_KEY=your_jwt_secret
   ```

3. **Initialize the database:**
   ```bash
   python create_db.py
   ```

4. **Start the Flask server:**
   ```bash
   cd backend_orbital
   python app.py
   ```
   The backend will run on `http://127.0.0.1:5000`

## Frontend Setup

1. **Navigate to frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Start the development server:**
   ```bash
   npm run dev
   ```
   The frontend will run on `http://localhost:5173`

4. **Build for production:**
   ```bash
   npm run build
   ```

## Usage

1. **Access the landing page** at `http://localhost:5173`
2. **Register a new account** by clicking "Try Demo Free"
3. **Login** with your credentials
4. **Access the dashboard** to:
   - View system alerts
   - Monitor missions
   - Calculate new mission sustainability scores
   - Search and filter missions

## Team Data Customization

To customize team member information, edit `/frontend/src/data/teamData.ts`:

```typescript
export const teamMembers: TeamMember[] = [
  {
    name: "Your Name",
    role: "Your Role",
    photo: "https://your-photo-url.jpg",
    bio: "Your bio",
    linkedin: "https://linkedin.com/in/yourprofile"
  },
  // Add more team members...
];
```

## Video Setup

To add your pitch video:
1. Place your video file in `/frontend/public/pitch-video.mp4`
2. The landing page will automatically display it

## API Endpoints

The Flask backend provides these main endpoints:

- **Auth:**
  - `POST /auth/register` - Register new user
  - `POST /auth/login` - Login and get JWT token

- **Missions:**
  - `POST /missions/calculate` - Calculate mission sustainability
  - `GET /missions/company_missions` - Get all company missions
  - `GET /missions/search?q=query` - Search missions

- **Dashboard:**
  - `GET /dashboard/` - Get global statistics

All mission and dashboard endpoints require JWT authentication.

## Technology Stack

### Backend
- Flask
- SQLAlchemy
- Flask-JWT-Extended
- Google Gemini AI
- Flask-CORS

### Frontend
- React 18
- TypeScript
- React Router
- Axios
- Vite

## Notes

- The backend uses SQLite by default (suitable for development/demo)
- CORS is enabled for local development
- JWT tokens are stored in localStorage
- All styling uses CSS custom properties for easy theme customization
