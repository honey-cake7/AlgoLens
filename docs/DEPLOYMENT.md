# Hosting AlgoLens online (Render + Vercel, free)

AlgoLens can run online for ₹0 in two free pieces ([decision 030](DECISIONS.md)):

```
https://<project>.vercel.app          Vercel (Hobby, free): the React page
        │  calls
        ▼
https://<service>.onrender.com        Render (free web service): the FastAPI API
```

- **Online, matching is word match only.** The free Render instance has 512 MB of RAM, which can't hold PyTorch, so the fine-tuned model isn't installed there. The app shows **Fine-tuned model** as "not installed on this server". It still works when you run AlgoLens on your own computer.
- **AI analysis is off** (demo mode) unless you add a Groq key on Render.
- Nothing is paid and no card is needed as far as Render's and Vercel's pages say. If a free tier changes, the site stops; nothing switches to a paid plan.

## One-time setup

Do these in order: the frontend needs the API's address, and the API needs the frontend's address.

### 1. API on Render

1. Sign in at **render.com** with your GitHub account.
2. **New → Blueprint**, then choose the `AlgoLens` repository. Render reads [render.yaml](../render.yaml): one free Python web service named `algolens-api`.
3. Render asks for `CORS_ORIGINS`. Enter the Vercel address you expect, such as `https://algolens.vercel.app`, or leave it empty and set it in step 3.
4. Click **Apply**. The first build takes a few minutes.
5. Copy the service address from the service page, such as `https://algolens-api.onrender.com`. If the name was taken, Render adds a suffix.
6. Check `https://<your-service>.onrender.com/api/v1/health` in a browser. It should show `"status":"ok"` and `"finetuned_available":false`.

### 2. Page on Vercel

1. Sign in at **vercel.com** with your GitHub account (Hobby plan, free for non-commercial use).
2. **Add New → Project**, then import the `AlgoLens` repository.
3. Set **Root Directory** to `frontend`. Vercel then uses [frontend/vercel.json](../frontend/vercel.json).
4. Under **Environment Variables**, add `VITE_API_BASE_URL` = your Render address from step 1, such as `https://algolens-api.onrender.com`. It's an address, not a secret. The build refuses anything but an `https://` address.
5. Click **Deploy**, then copy the site address, such as `https://algolens.vercel.app`.

### 3. Connect them

1. In Render, open the service → **Environment**, and set `CORS_ORIGINS` to the exact Vercel address from step 2, with no trailing slash. Render restarts the service.
2. Open the Vercel address. The footer should say **Backend connected**, and **Find similar problems** should work.

## Updates

- **API:** Render deploys each new commit on `main` after the GitHub CI checks pass (`autoDeployTrigger: checksPass`).
- **Page:** Vercel deploys each new commit on `main`. Branches get preview addresses. Those are blocked by the API's CORS unless you add them to `CORS_ORIGINS` (comma-separated).
- If you change `VITE_API_BASE_URL`, redeploy on Vercel: the address is built into the page and its security policy.

## Optional: AI analysis

In Render → **Environment**, add a **secret** `GROQ_API_KEY` and set `LLM_PROVIDER=groq`. Anyone with the link can then use your Groq quota, up to `GROQ_REQUESTS_PER_MINUTE` (5) for the whole server. Never put the key in Vercel or in any `VITE_*` variable: those end up in the page.

## What visitors see

- **Sleeping API:** Render's free service sleeps after 15 minutes without visits and takes about a minute to wake. The page starts waking it as soon as it opens and shows "Waking the server… this can take up to a minute". Visitors can paste their problem meanwhile.
- **Security:** the page may load only its own files and call only its own address and the Render API. The policy is written into `index.html` at build time from `VITE_API_BASE_URL`. Vercel adds no-framing, nosniff and no-referrer headers. The API keeps the strict headers from [SECURITY.md](SECURITY.md).

## Try the hosted setup locally

This runs the same two pieces on your computer, on different ports, like the real thing:

```powershell
# API, like Render: base dependencies only, allowing the local page's address.
$env:CORS_ORIGINS = "http://127.0.0.1:4173"
backend/.venv/Scripts/python.exe -m uvicorn app.main:app --app-dir backend --port 8002
```

```powershell
# Page, like Vercel: built with the API's address, then served on 4173.
cd frontend
$env:VITE_API_BASE_URL = "http://127.0.0.1:8002"
npm.cmd run build
npm.cmd run preview -- --port 4173
```

Then open http://127.0.0.1:4173.
