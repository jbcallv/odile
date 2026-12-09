# Odile

Private beauty advice about your face. Three selfies, an honest reading, looks that suit you, previewed on your own face.

## Stack

| Part | Tool |
| --- | --- |
| Web app and site | SvelteKit (Svelte 5), deployed on Netlify |
| API | FastAPI (Python), deployed on Render |
| Sign in, database, photo storage | Supabase (project `odile`, already set up) |
| Face mapping, preview and background removal | MediaPipe, runs in the browser |
| High-resolution makeup renders and site photos | Gemini 3 Pro Image (Nano Banana Pro), edits kept inside makeup masks |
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
| `SUPABASE_SECRET_KEY` | https://supabase.com/dashboard/project/bljcdtokzjnqdebthwjl/settings/api-keys (Secret keys) |
| `ANTHROPIC_API_KEY` | https://console.anthropic.com/settings/keys |
| `STRIPE_SECRET_KEY` | https://dashboard.stripe.com/test/apikeys (test mode first) |
| `STRIPE_WEBHOOK_SECRET` | https://dashboard.stripe.com/test/webhooks (step 4) |
| `GEMINI_API_KEY` | https://aistudio.google.com/apikey (billing on; used for makeup renders and site photos) |

### 2. Deploy the backend on Render

1. https://dashboard.render.com/blueprints > New Blueprint Instance > pick this repo. It reads `render.yaml`.
2. Fill in the variables it asks for: the four keys above, `SUPABASE_URL=https://bljcdtokzjnqdebthwjl.supabase.co`, and `FRONTEND_URL` (use `http://localhost:5173` until step 3, then the Netlify URL).
3. Open `https://YOUR-RENDER-URL/health`. It should say `{"status":"ok"}`.

### 3. Deploy the frontend on Netlify

1. https://app.netlify.com/start > Import from GitHub > pick this repo.
2. Base directory: `odile-frontend`. Netlify reads the rest from `netlify.toml`.
3. Environment variables: copy the three lines from `odile-frontend/.env.example`, with `PUBLIC_API_URL` set to the Render URL.
4. Deploy, then put the Netlify URL into `FRONTEND_URL` on Render.

### 4. Stripe webhook

https://dashboard.stripe.com/test/webhooks > Add endpoint `https://YOUR-RENDER-URL/webhooks/stripe`, event `checkout.session.completed`. Copy the signing secret into `STRIPE_WEBHOOK_SECRET` on Render.

### 5. Sign in

- Redirect URLs: https://supabase.com/dashboard/project/bljcdtokzjnqdebthwjl/auth/url-configuration. Set the Site URL to the Netlify URL and add `https://YOUR-NETLIFY-URL/**` and `http://localhost:5173/**`.
- Email sign in works with no extra setup.
- Google: create an OAuth client (Web application) at https://console.cloud.google.com/apis/credentials with redirect URI `https://bljcdtokzjnqdebthwjl.supabase.co/auth/v1/callback`, then paste the ID and secret at https://supabase.com/dashboard/project/bljcdtokzjnqdebthwjl/auth/providers.
- Apple: needs an Apple Developer account. Create a Services ID at https://developer.apple.com/account/resources/identifiers/list/serviceId with the same callback URL, then fill in Apple on the Supabase providers page.

### Run locally

```
cd odile-backend && cp .env.example .env && python -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt && uvicorn app.main:app --reload
cd odile-frontend && cp .env.example .env && npm install && npm run dev
```

For local payments: `stripe listen --forward-to localhost:8000/webhooks/stripe`.

## Products

Product photos: upload a square JPG named after the product id to the public `site` bucket at `products/<id>.jpg` (Supabase > Storage). The app picks it up automatically and shows the shade swatch until a photo exists.

## Site photography

Brand photos live in the public `site` bucket under `brand/`. To regenerate them with Gemini: `cd odile-backend && python -m scripts.generate_site_images`. Prompts are in `app/site_shots.py`.

Looks only recommend products listed in `odile-backend/app/data/products.json`. The starter list is 10 real products with Sephora prices, links and product photos (checked December 2026). Swap the links for affiliate links, and re-host or license the photos before launch.

## Later

- iPhone App Store: wrap the frontend with Capacitor.
- Artist workflow for designed looks and booking for consultations. Orders are already recorded as paid in the `orders` table.
