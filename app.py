"""
IT Support RAG Assistant — Streamlit UI.

Paste a support ticket to receive:
  • AI-generated step-by-step resolution
  • Similar past cases
  • Referenced knowledge base documents with citations
  • Confidence score + escalation flag
"""

import streamlit as st

from rag_engine import RAGEngine

# ── Page configuration ──────────────────────────────────────────────────────

st.set_page_config(
    page_title="IT Support RAG Assistant",
    page_icon="🎫",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ───────────────────────────────────────────────────────────────

st.markdown(
    """
    <style>
    /* ---- Main card ---- */
    .rag-card {
        background: #1e2130;
        border: 1px solid #2d3250;
        border-radius: 10px;
        padding: 20px 24px;
        margin-bottom: 16px;
    }
    /* ---- Resolution block ---- */
    .resolution-box {
        background: #0d1117;
        color: #c9d1d9;
        border-left: 4px solid #4a9eff;
        border-radius: 6px;
        padding: 16px 20px;
        font-family: 'Segoe UI', sans-serif;
        font-size: 0.95rem;
        line-height: 1.6;
    }
    .resolution-box code {
        color: #0d1117;
    }
    .resolution-box p {
        margin: 0.2rem 0;
    }
    .resolution-box ul,
    .resolution-box ol {
        margin: 0.2rem 0;
        padding-left: 1.4rem;
    }
    .resolution-box li {
        margin: 0.1rem 0;
    }
    /* ---- Escalation banner ---- */
    .escalation-banner {
        background: linear-gradient(135deg, #ff4d4d22, #ff000011);
        border: 2px solid #ff4d4d;
        border-radius: 8px;
        padding: 14px 20px;
        margin-bottom: 16px;
    }
    /* ---- Confidence bar label ---- */
    .conf-label {
        font-size: 0.85rem;
        font-weight: 600;
        margin-bottom: 4px;
    }
    /* ---- Ticket meta chips ---- */
    .chip {
        display: inline-block;
        padding: 2px 10px;
        border-radius: 12px;
        font-size: 0.75rem;
        font-weight: 600;
        margin-right: 6px;
    }
    .chip-critical { background:#ff4d4d33; color:#ff4d4d; border:1px solid #ff4d4d55; }
    .chip-high     { background:#ff8c0033; color:#ff8c00; border:1px solid #ff8c0055; }
    .chip-medium   { background:#ffd70033; color:#ffd700; border:1px solid #ffd70055; }
    .chip-low      { background:#00c85333; color:#00c853; border:1px solid #00c85355; }
    /* ---- Source citation pill ---- */
    .source-pill {
        background: #1a2035;
        border: 1px solid #3a4a6a;
        border-radius: 4px;
        padding: 4px 10px;
        font-size: 0.78rem;
        color: #8ab4f8;
        margin-top: 8px;
        display: inline-block;
    }
    /* ---- Similarity badge ---- */
    .sim-badge {
        float: right;
        font-size: 0.78rem;
        color: #a0a8c0;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ── Helpers ──────────────────────────────────────────────────────────────────

SEVERITY_COLORS = {"critical": "chip-critical", "high": "chip-high", "medium": "chip-medium", "low": "chip-low"}

SAMPLE_TICKETS = {
    "VPN authentication failure": (
        "I can't connect to the corporate VPN from home. "
        "Every time I enter my credentials I get 'Authentication failed'. "
        "I've verified my username and password multiple times. "
        "This started this morning and I have an important presentation in 2 hours."
    ),
    "Teams crashes after update": (
        "Microsoft Teams crashes immediately on startup with no error message. "
        "This started right after Windows pushed a security update last night. "
        "All other Office apps open fine. I've restarted twice already."
    ),
    "Suspicious phishing email": (
        "I received an email that looks like it's from IT Support asking me to "
        "click a link and verify my Microsoft credentials. The sender address is "
        "'itsupport@company-secure.net'. I haven't clicked anything yet but I'm worried."
    ),
    "Laptop battery won't charge": (
        "My Dell Latitude 7420 laptop stopped charging. The power adapter light is on "
        "but the battery percentage keeps going down — now at 15%. "
        "I have a full day of back-to-back meetings."
    ),
    "Excel file corrupted": (
        "I tried to open an important Excel file I've been working on for weeks and now "
        "I get 'Excel found unreadable content'. After recovery some data is gone. "
        "I need this file for a client review tomorrow morning."
    ),
}


def _confidence_color(score: float) -> str:
    if score >= 0.75:
        return "#00c853"
    if score >= 0.45:
        return "#ffd700"
    return "#ff4d4d"


def _confidence_label(score: float) -> str:
    if score >= 0.75:
        return "High Confidence"
    if score >= 0.45:
        return "Medium Confidence"
    return "Low Confidence"


def _similarity_pct(distance: float) -> str:
    return f"{max(0.0, (1.0 - float(distance)) * 100):.1f}% match"


@st.cache_resource(show_spinner=False)
def load_engine() -> RAGEngine:
    return RAGEngine()


# ── Sidebar ───────────────────────────────────────────────────────────────────

with st.sidebar:
    st.markdown("## ⚙️ Settings")

    n_similar = st.slider(
        "Similar cases to retrieve",
        min_value=1,
        max_value=5,
        value=3,
        help="Number of past tickets to fetch from the vector store.",
    )

    escalation_threshold = st.slider(
        "Escalation threshold",
        min_value=0.10,
        max_value=0.80,
        value=0.45,
        step=0.05,
        help="Tickets with a confidence score below this value trigger an escalation flag.",
    )

    st.divider()
    st.markdown("## 📋 Sample Tickets")
    st.caption("Click to load a sample into the input field.")

    for label in SAMPLE_TICKETS:
        if st.button(label, use_container_width=True):
            st.session_state["ticket_input"] = SAMPLE_TICKETS[label]

    st.divider()
    st.markdown(
        """
        **Stack**
        - 🦜 LangChain + Claude API
        - 🗄️ ChromaDB (cosine similarity)
        - 🤗 HuggingFace Embeddings
        - 🖥️ Streamlit
        """
    )

# ── Main layout ───────────────────────────────────────────────────────────────

st.title("🎫 IT Support RAG Assistant")
st.markdown(
    "Paste a support ticket below. The assistant retrieves similar past cases "
    "and knowledge base documents, then generates a step-by-step resolution "
    "with source citations and a confidence score."
)

ticket_input = st.text_area(
    "Support Ticket",
    key="ticket_input",
    height=160,
    placeholder="Describe the issue here — include error messages, device model, "
    "when it started, and any steps already tried.",
)

col_btn, col_clear = st.columns([1, 5])
with col_btn:
    submitted = st.button("🔍 Analyse Ticket", type="primary", use_container_width=True)
with col_clear:
    cleared = st.button("Clear", use_container_width=False)

if cleared:
    st.session_state["ticket_input"] = ""
    st.rerun()

# ── Processing ────────────────────────────────────────────────────────────────

if submitted:
    if not ticket_input.strip():
        st.warning("Please enter a support ticket before clicking Analyse.")
        st.stop()

    # Load (or retrieve cached) engine
    with st.spinner("Initialising RAG engine — downloading embedding model on first run…"):
        try:
            engine = load_engine()
        except ValueError as exc:
            st.error(f"Configuration error: {exc}")
            st.stop()

    with st.spinner("Retrieving similar cases and generating resolution…"):
        try:
            result = engine.process_ticket(
                ticket_input.strip(),
                n_similar=n_similar,
            )
            # Override threshold with sidebar value at display time
            result["escalation_needed"] = result["confidence"] < escalation_threshold
        except Exception as exc:
            st.error(f"An error occurred while processing the ticket:\n\n{exc}")
            st.stop()

    # ── Results ────────────────────────────────────────────────────────────

    st.divider()

    # ── Confidence score ──────────────────────────────────────────────────

    conf = result["confidence"]
    conf_color = _confidence_color(conf)
    conf_label = _confidence_label(conf)

    st.markdown("### 📊 Confidence Score")
    col_score, col_meta = st.columns([3, 1])
    with col_score:
        st.markdown(
            f'<p class="conf-label" style="color:{conf_color};">'
            f'{conf_label} — {conf * 100:.1f}%</p>',
            unsafe_allow_html=True,
        )
        st.progress(conf)
    with col_meta:
        st.metric(label="Score", value=f"{conf:.2f}", delta=None)

    # ── Escalation banner ────────────────────────────────────────────────

    if result["escalation_needed"]:
        st.markdown(
            f"""
            <div class="escalation-banner">
                <strong>⚠️ Escalation Required</strong><br>
                Confidence score <b>{conf * 100:.1f}%</b> is below the escalation
                threshold of <b>{escalation_threshold * 100:.0f}%</b>. This ticket
                should be reviewed by a Tier-2 engineer or subject-matter expert
                before sending a response to the user.
            </div>
            """,
            unsafe_allow_html=True,
        )

    # ── Proposed resolution ──────────────────────────────────────────────

    st.markdown("### 🛠️ Proposed Resolution")
    st.markdown(
        f'<div class="resolution-box">{result["resolution"]}</div>',
        unsafe_allow_html=True,
    )

    st.divider()

    # ── Similar past cases ───────────────────────────────────────────────

    st.markdown("### 🗂️ Similar Past Cases")
    if result["similar_tickets"]:
        for i, (doc, dist) in enumerate(result["similar_tickets"], 1):
            sev = doc.metadata.get("severity", "low")
            chip_cls = SEVERITY_COLORS.get(sev, "chip-low")
            sim_pct = _similarity_pct(dist)
            cat = doc.metadata.get("category", "").capitalize()

            with st.expander(
                f"#{i} — {doc.metadata['title']}  ({sim_pct})",
                expanded=(i == 1),
            ):
                st.markdown(
                    f'<span class="chip {chip_cls}">{sev.upper()}</span>'
                    f'<span class="chip" style="background:#2a3050;color:#aab4d8;'
                    f'border:1px solid #3a4a6a;">{cat}</span>'
                    f'<span class="sim-badge">{doc.metadata["doc_id"]}</span>',
                    unsafe_allow_html=True,
                )
                st.markdown("**Issue description**")
                st.caption(doc.page_content)
                st.markdown("**Resolution steps**")
                st.info(doc.metadata["resolution"])
    else:
        st.info("No similar past cases were found for this ticket.")

    # ── Knowledge base citations ─────────────────────────────────────────

    st.markdown("### 📚 Referenced Knowledge Base Documents")
    if result["kb_docs"]:
        for i, (doc, dist) in enumerate(result["kb_docs"], 1):
            sim_pct = _similarity_pct(dist)
            cat = doc.metadata.get("category", "").capitalize()

            with st.expander(
                f"[{doc.metadata['doc_id']}] {doc.metadata['title']}  ({sim_pct})",
                expanded=(i == 1),
            ):
                st.markdown(
                    f'<span class="chip" style="background:#2a3050;color:#aab4d8;'
                    f'border:1px solid #3a4a6a;">{cat}</span>',
                    unsafe_allow_html=True,
                )
                st.markdown(doc.page_content[:800] + ("…" if len(doc.page_content) > 800 else ""))
                st.markdown(
                    f'<div class="source-pill">📎 {doc.metadata["source"]}</div>',
                    unsafe_allow_html=True,
                )
    else:
        st.info("No relevant knowledge base documents were found.")

    # ── Debug / raw scores ───────────────────────────────────────────────

    with st.expander("🔬 Raw retrieval scores (debug)", expanded=False):
        st.markdown("**Past ticket distances** (lower = more similar)")
        for doc, dist in result["similar_tickets"]:
            st.text(f"  {doc.metadata['doc_id']}  {doc.metadata['title'][:50]}  dist={dist:.4f}")
        st.markdown("**KB document distances**")
        for doc, dist in result["kb_docs"]:
            st.text(f"  {doc.metadata['doc_id']}  {doc.metadata['title'][:50]}  dist={dist:.4f}")
