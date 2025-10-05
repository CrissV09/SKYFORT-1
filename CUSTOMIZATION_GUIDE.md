# SkyFort Customization Guide

This guide helps you customize the SkyFort landing page and team information.

## Replacing the YouTube Video

1. Open `frontend/src/pages/LandingPage.tsx`
2. Find this line (around line 53):
   ```tsx
   src="https://www.youtube.com/embed/dQw4w9WgXcQ"
   ```
3. Replace `dQw4w9WgXcQ` with your YouTube video ID
   - Example: If your video URL is `https://youtube.com/watch?v=YOUR_VIDEO_ID`
   - Use: `src="https://www.youtube.com/embed/YOUR_VIDEO_ID"`

## Updating Team Members

1. Open `frontend/src/data/teamData.ts`
2. Edit the `teamMembers` array with your team information:

```typescript
export const teamMembers: TeamMember[] = [
  {
    name: "Your Name",
    role: "Your Role",
    photo: "https://your-photo-url.com/photo.jpg",
    bio: "Your bio description",
    linkedin: "https://linkedin.com/in/your-profile"
  },
  // Add 5 more team members...
];
```

### Photo Requirements
- Use circular/square photos (they will be displayed as circles)
- Recommended size: 400x400px or larger
- Use professional headshots
- Free stock photos available at: https://pexels.com

## Color Scheme

The app uses a modern space-tech theme with:
- **Primary Blue**: `#0066CC`
- **Secondary Cyan**: `#00A3E0`
- **Dark Space**: `#0A1628` to `#2A4365` (gradient)
- **White/Gray**: `#FFFFFF` to `#1A242E`

To modify colors, edit `frontend/src/index.css` variables under `:root`.

## Mission Dashboard Features

The dashboard automatically shows:
- **Real-time alerts** for collision and debris risks
- **Sustainability scores** (0-10 scale)
- **AI-powered recommendations** from Google's Gemini LLM
- **Mission metrics** (mass, altitude, lifetime)

All data is stored in SQLite and calculated by the backend API.

## Running the Application

### Backend (Python/Flask)
```bash
cd backend_orbital
python app.py
```

### Frontend (React/Vite)
```bash
cd frontend
npm install
npm run dev
```

The frontend will run on `http://localhost:5173`
The backend API runs on `http://localhost:5000`

## Authentication

- Users can register with any email (doesn't need to be real for demo)
- Passwords are hashed with bcrypt
- JWT tokens are used for authentication
- Each user is associated with a company

## Key Features to Highlight

1. **SaaS Platform**: Scalable for multiple companies
2. **AI-Powered**: Uses Google Gemini for recommendations
3. **Real-time Monitoring**: Alerts for risks and violations
4. **Compliance Ready**: Helps align with space regulations
5. **Custom Telemetry**: Can integrate company-specific data

## Support

For questions or issues, refer to the README.md file.
