# IT Support RAG Assistant

A Retrieval-Augmented Generation (RAG) application that helps IT support teams resolve tickets faster. Paste any support ticket to receive AI-generated step-by-step resolution steps, similar past cases, referenced knowledge base documents with full source citations, and a confidence score that triggers an escalation flag when the match quality is low.

---

## Features

| Feature | Details |
|---|---|
| **Resolution generation** | Claude produces numbered, actionable steps grounded in retrieved context |
| **Similar past cases** | Top-k past tickets retrieved by semantic similarity from ChromaDB |
| **Knowledge base citations** | Relevant articles shown with full source references |
| **Confidence score** | Weighted average of cosine similarities (0–100%) with colour-coded indicator |
| **Escalation flag** | Automatic warning when confidence falls below a configurable threshold |
| **Adjustable settings** | Sidebar controls for number of retrieved cases and escalation threshold |
| **Sample tickets** | Five one-click example tickets covering VPN, crash, phishing, hardware, and data |

---

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         Streamlit UI                            │
│  ┌──────────────┐  ┌──────────────────┐  ┌──────────────────┐  │
│  │ Ticket input │  │ Confidence meter  │  │ Escalation flag  │  │
│  └──────┬───────┘  └────────┬─────────┘  └────────┬─────────┘  │
└─────────┼────────────────────┼────────────────────┼────────────-┘
          │                    │                    │
          ▼                    ▼                    ▼
┌─────────────────────────────────────────────────────────────────┐
│                         RAG Engine                              │
│                                                                 │
│  1. Embed ticket text  (HuggingFace all-MiniLM-L6-v2)          │
│  2. Retrieve top-k similar past tickets  ──► ChromaDB           │
│  3. Retrieve top-k KB articles           ──► ChromaDB           │
│  4. Calculate confidence score (cosine similarity weighted)     │
│  5. Generate resolution ──► Claude claude-sonnet-4-6            │
└─────────────────────────────────────────────────────────────────┘
          │                               │
          ▼                               ▼
   ChromaDB (in-memory)          Anthropic Claude API
   ├── past_tickets collection    claude-sonnet-4-6
   └── knowledge_base collection
```

### Confidence Scoring

```
confidence = mean(ticket_similarities × 1.3  +  kb_similarities)
           where similarity = max(0, 1 − cosine_distance)
```

- **≥ 75%** → High Confidence (green)
- **45–74%** → Medium Confidence (yellow)
- **< 45%**  → Low Confidence (red) → escalation flag triggered

---

## Tech Stack

- **LLM** — [Anthropic Claude](https://www.anthropic.com/) (`claude-sonnet-4-6`) via `langchain-anthropic`
- **Orchestration** — [LangChain](https://python.langchain.com/) (`langchain`, `langchain-core`)
- **Vector store** — [ChromaDB](https://www.trychroma.com/) via `langchain-chroma`
- **Embeddings** — `all-MiniLM-L6-v2` via `langchain-huggingface` + `sentence-transformers`
- **UI** — [Streamlit](https://streamlit.io/)

---

## Project Structure

```
python-lag-app/
├── app.py               # Streamlit UI — page config, sidebar, results display
├── rag_engine.py        # RAGEngine class — retrieval, scoring, generation
├── data/
│   ├── __init__.py
│   └── dummy_data.py    # 20 past support tickets + 15 KB articles
├── requirements.txt     # Python dependencies
├── .env.example         # Environment variable template
└── README.md
```

---

## Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/your-username/python-lag-app.git
cd python-lag-app
```

### 2. Create a virtual environment

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

> **Note:** The `sentence-transformers` package downloads the `all-MiniLM-L6-v2` model (~90 MB) on first run. It is cached automatically for subsequent runs.

### 4. Configure your Anthropic API key

```bash
cp .env.example .env
```

Open `.env` and replace the placeholder:

```
ANTHROPIC_API_KEY=sk-ant-...
```

Get your key from [console.anthropic.com](https://console.anthropic.com/).

### 5. Run the app

```bash
streamlit run app.py
```

The app opens at **http://localhost:8501**.

---

## Usage

1. **Paste a support ticket** into the text area, or click one of the sample tickets in the sidebar.
2. Click **Analyse Ticket**.
3. The app returns:
   - **Proposed Resolution** — numbered steps from Claude grounded in retrieved context
   - **Confidence Score** — colour-coded progress bar (green / yellow / red)
   - **Escalation Warning** — shown automatically when confidence is below the threshold
   - **Similar Past Cases** — expandable cards with severity badge, issue description, and resolution
   - **Referenced Knowledge Base Documents** — expandable cards with full source citation
4. Adjust **Similar cases to retrieve** and **Escalation threshold** in the sidebar as needed.

---

## Dummy Data

The repository ships with synthetic data that covers five IT support categories:

| Category | Past Tickets | KB Articles |
|---|---|---|
| Network | VPN auth failure, WiFi drops, shared drive access, slow internet, printer | VPN guide, network/shared drive guide, printer guide, remote work security |
| Software | Teams crash, Outlook sync, OneDrive sync, Chrome crash, Excel corruption | Teams guide, Outlook guide, OneDrive guide, video conferencing guide, backup guide |
| Hardware | Battery, monitor, USB, BSOD, slow PC | Hardware guide, performance guide |
| Account | Lockout, password reset, MFA, new employee setup, software permission | Password policy, MFA guide, software installation policy |
| Security | Phishing email, BSOD investigation | Security incident response |

---

## Configuration Reference

| Variable | Default | Description |
|---|---|---|
| `ANTHROPIC_API_KEY` | *(required)* | Your Anthropic API key |
| Escalation threshold (sidebar) | `0.45` | Tickets below this confidence trigger escalation |
| Similar cases (sidebar) | `3` | Number of past tickets retrieved per query |

---

## Extending the App

- **Swap in your own data** — replace the lists in `data/dummy_data.py` with real ticket exports.
- **Persistent vector store** — pass `persist_directory="./chroma_db"` to `Chroma.from_documents()` in `rag_engine.py` to avoid re-embedding on every restart.
- **Different embedding model** — change `EMBEDDING_MODEL` in `rag_engine.py` (e.g., `"all-mpnet-base-v2"` for higher accuracy).
- **Streaming responses** — replace `chain.invoke(...)` with `chain.stream(...)` and wrap with `st.write_stream()` for real-time output.
- **Authentication** — add `streamlit-authenticator` or an SSO layer for production deployments.

---

## License

MIT
#   r a g - s u p p o r t - a s s i s t a n t  
 #   r a g - s u p p o r t - a s s i s t a n t  
 