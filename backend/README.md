# Optional AI backend
The website works fully without this. Only deploy it if you want the AI chat.
1. Create a free web service on Render.com from this `backend/` folder.
2. Build: `pip install -r requirements.txt` — Start: `uvicorn main:app --host 0.0.0.0 --port $PORT`
3. Add env vars from `.env.example` (OPENAI_API_KEY lives ONLY here, never in the website files).
4. Put the service URL into `assets/js/config.js` -> `aiApiBase`.
