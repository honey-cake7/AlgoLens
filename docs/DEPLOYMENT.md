# Hosting AlgoLens online (free Hugging Face Space)

AlgoLens can run online as **one Docker container** on a free Hugging Face Space ([decision 030](DECISIONS.md)). The container serves the built React app and the FastAPI backend on one address and includes the fine-tuned retrieval model. The page calls `/api` on its own address, so there is no CORS setup. It costs ₹0: free CPU hardware, no card, no paid fallback.

## Addresses

After deploying, the app has two addresses:

- `https://huggingface.co/spaces/<hf-username>/<space-name>`: Hugging Face's page, with the app inside a frame.
- `https://<hf-username>-<space-name>.hf.space`: the app on its own, full screen. Share this one.

## One-time setup

1. **Create a Hugging Face account** at huggingface.co. No card is needed.
2. **Create a Space**: New Space → SDK **Docker** → template **Blank** → hardware **CPU basic (free)** → visibility **Public**. Note its full name, such as `your-hf-name/algolens`.
3. **Create an access token**: Settings → Access Tokens → **Fine-grained**. Give it write access to that Space only.
4. **Add two settings to the GitHub repository** (Settings → Secrets and variables → Actions):
   - Secret `HF_TOKEN`: the token from step 3.
   - Variable `HF_SPACE`: the Space's full name, such as `your-hf-name/algolens`.

## Deploy (and update later)

1. On GitHub, open **Actions → Deploy to Hugging Face Space → Run workflow**.
2. The workflow copies `main` to the Space, with [deploy/huggingface/README.md](../deploy/huggingface/README.md) as the Space's README. The Space then builds the [Dockerfile](../Dockerfile). The first build takes about 10–15 minutes.
3. Run the workflow again after merging changes into `main`. Nothing deploys automatically.

The build downloads the fine-tuned model once from its pinned GitHub Release and refuses it if the sha256 differs. The running app never downloads anything (`HF_HUB_OFFLINE=1`).

## Settings in the Space

The container starts with safe defaults:

| Setting | Default | Meaning |
|---|---|---|
| `LLM_PROVIDER` | `fake` | Demo mode: real constraint analysis and similar problems, fixed example hints. |
| `RETRIEVAL_METHOD` | `tfidf` | Word match by default; visitors can pick **Fine-tuned model** in the app. |
| `GROQ_REQUESTS_PER_MINUTE` | `5` | Cap on live Groq calls for the whole server. |

To turn on AI analysis, open the Space's **Settings → Variables and secrets** and add:
- a **secret** `GROQ_API_KEY`;
- a variable `LLM_PROVIDER=groq`.

The Space then restarts. Anyone who can open the site can use your Groq quota, up to the per-minute cap. Keep the key in Space secrets only, never in the repository or a `VITE_*` variable.

## Try the container locally

Docker can run the same image on your computer:

```powershell
docker build -t algolens-space:local .
docker run --rm -p 7860:7860 algolens-space:local
```

Then open http://localhost:7860.

## Limits

- **Sleeping:** the free Space sleeps after about two days without visits. The next visit waits about a minute for it to wake, and the first fine-tuned search then loads the model (about 15–20 s; 17.8 s in a local test).
- **Image size:** about 2 GB, mostly CPU PyTorch, so builds take a while.
- **Public files:** a public Space shows its files. The repository has no secrets.
- **Free tier changes:** if Hugging Face changes its free tier, the site stops. Nothing switches to a paid plan.
- **Security headers:** API responses keep the strict policy from [SECURITY.md](SECURITY.md). Pages get a separate policy: only this site's own files, only this site's API, no inline scripts, and framing only by huggingface.co.
