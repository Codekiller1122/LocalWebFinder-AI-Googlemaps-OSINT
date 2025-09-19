    # LocalWebFinder AI+Voice - Starter Project

This starter app helps discover and verify local businesses without websites using Google Maps, OSINT checks, AI placeholders, and Twilio voice agent calls.

## Features
- Google Places search endpoint (requires API key)
- Admin-manageable Business model with lat/lng, website flag, and verification notes
- Twilio outbound call flow (start_call_verification) that records responses and saves a Verification record
- OSINT check placeholder endpoint (integrate OpenAI and social APIs for real analysis)

## Quickstart
1. unzip and cd into project
2. Set backend/.env.example with keys (GOOGLE_MAPS_API_KEY, TWILIO creds, PUBLIC_BASE_URL)
3. Run with Docker Compose: `docker-compose up --build`
4. In backend container, run migrations and seed demo:
   ```bash
   python manage.py migrate
   python manage.py seed_demo
   ```
5. Open frontend http://localhost:3000 (set REACT_APP_GOOGLE_MAPS_KEY in frontend/.env)

## Notes
- This is a starter scaffold. To add full AI analysis, integrate OpenAI for text analysis and a transcription service for recordings.
- Respect privacy and legal constraints when doing OSINT and automated calling. Provide opt-out and consent flows for businesses.
