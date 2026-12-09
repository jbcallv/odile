# Odile

Private beauty advice about your face. Three selfies, an honest reading, looks that suit you, previewed on your own face.

## Stack

| Part | Tool |
| --- | --- |
| Web app and site | SvelteKit (Svelte 5), deployed on Vercel |
| API | FastAPI (Python), deployed on Render |
| Sign in, database, photo storage | Supabase (project `odile`, already set up) |
| Face mapping and makeup preview | MediaPipe Face Landmarker, runs in the browser |
| Face reading and looks | Claude API with vision |
| Payments | Stripe Checkout |

```
odile-frontend/   SvelteKit app: marketing page at /, the app at /app
odile-backend/    FastAPI: analysis, checkout, Stripe webhook
```

## What is already done

- Supabase project `odile` with `analyses` and `orders` tables, a private `selfies` bucket, and row level security so each user only sees their own data.
- The frontend `.env.example` already has the Supabase URL and publishable key.

## Setup

### 1. Keys to collect

| Key | Where |
| --- | --- |
| `SUPABASE_SECRET_KEY` | Supabase dashboard > Project Settings > API Keys > Secret key |
| `ANTHROPIC_API_KEY` | console.anthropic.com > API Keys |
| `STRIPE_SECRET_KEY` | dashboard.stripe.com > Developers > API keys (start with the test key) |
| `STRIPE_WEBHOOK_SECRET` | Created in step 4 |

### 2. Backend

```
cd odile-backend
cp .env.example .env
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### 3. Frontend

```
cd odile-frontend
cp .env.example .env
npm install
npm run dev
```

Open http://localhost:5173/app. Email sign in works right away.

### 4. Stripe webhook

Local: `stripe listen --forward-to localhost:8000/webhooks/stripe` prints a `whsec_...` secret for `.env`.

Production: Stripe > Developers > Webhooks > Add endpoint `https://YOUR-API/webhooks/stripe`, event `checkout.session.completed`, then copy its signing secret.

### 5. Apple and Google sign in

Supabase > Authentication > Sign In / Providers:

- Google: create an OAuth client in Google Cloud Console and paste its client ID and secret.
- Apple: needs an Apple Developer account. Create a Services ID and a key, then paste them.

Supabase > Authentication > URL Configuration: set the Site URL to your live frontend and add `http://localhost:5173/**` and `https://YOUR-SITE/**` as redirect URLs.

### 6. Deploy

- Frontend: import the repo in Vercel, root directory `odile-frontend`, add the three `PUBLIC_` variables, with `PUBLIC_API_URL` set to the live API.
- Backend: in Render, New > Blueprint, pick this repo (it reads `render.yaml`), then add the backend variables. Set `FRONTEND_URL` to the live Vercel URL.

## Products

Looks only recommend products listed in `odile-backend/app/data/products.json`. The starter list uses real products, but check the shade colors and add `price_cents` and `url` (affiliate links work) before launch.

## Later

- iPhone App Store: wrap the frontend with Capacitor.
- Artist workflow for designed looks and booking for consultations. Orders are already recorded as paid in the `orders` table.
