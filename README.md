<p align="center"><img src="docs/assets/banner.svg" alt="DocuMind, an AI-powered document learning platform, in development" width="100%"></p>

DocuMind is meant to help students and individual learners study from their own PDFs: ask questions, get simpler summaries and practice what they read.

> **Status: in development.** The backend foundation is being built on the [`staging`](https://github.com/yangneom/Documind/tree/staging) branch. The learning features are not built yet.

<p align="center"><img src="docs/assets/divider.svg" alt="" width="100%"></p>

## Where it stands
**In the code**

- FastAPI app with a versioned `/api/v1` prefix and a health endpoint
- Settings managed with Pydantic
- MongoDB and Backblaze B2 client setup
- Module layout for authentication, documents, chat and summaries
- A starter GitHub Actions workflow

**Planned features**

- PDF upload and processing
- Question answering and simplified summaries
- Flashcards, practice quizzes, key concepts and definitions
- Learning progress tracking
- Daily learning questions through Telegram

## Stack
| Layer | In the code | Planned |
| :-- | :-- | :-- |
| Backend | Python, FastAPI | Redis-backed background workers |
| Data and storage | MongoDB and Backblaze B2 clients | Document storage and data models |
| Frontend | | Next.js, React, TypeScript, Tailwind CSS |
| AI and PDF | | OpenAI API, PyMuPDF |
| Automation | | n8n, Telegram Bot API |
| Delivery | GitHub Actions starter | Docker, NGINX, Cloudflare, Sentry |

## Planned architecture
A modular monolith: one FastAPI application split into feature modules.

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#FCE8EE','primaryBorderColor':'#D9849C','primaryTextColor':'#4F4855','lineColor':'#8E8792','secondaryColor':'#EEE9F8','tertiaryColor':'#FFF8F0'}}}%%
flowchart LR
    U[Next.js app] --> N[NGINX]
    N --> A[FastAPI]
    A --> M[(MongoDB)]
    A --> S[(Backblaze B2)]
    A --> R[(Redis queue)]
    R --> W[Workers]
    W --> O[OpenAI API]
    T[Telegram] <--> F[n8n]
    F <--> A
```

The production design adds redundancy: three API instances, two load balancers with failover and a three-member MongoDB replica set.

## Run the backend
Requires Python 3.14.

```bash
git clone -b staging https://github.com/yangneom/Documind.git
cd Documind/backend
python -m venv .venv
source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Then open `http://127.0.0.1:8000/api/v1/health`.
