"""
RAG engine: retrieves similar past tickets and knowledge base articles,
calculates a confidence score, and generates a resolution with Claude.
"""

import os
from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_huggingface import HuggingFaceEmbeddings

from data.dummy_data import KNOWLEDGE_BASE, PAST_TICKETS

load_dotenv()

ESCALATION_THRESHOLD = 0.45
EMBEDDING_MODEL = "all-MiniLM-L6-v2"


class RAGEngine:
    def __init__(self):
        self.embeddings = HuggingFaceEmbeddings(
            model_name=EMBEDDING_MODEL,
            model_kwargs={"device": "cpu"},
            encode_kwargs={"normalize_embeddings": True},
        )

        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key:
            raise ValueError(
                "ANTHROPIC_API_KEY is not set. "
                "Copy .env.example to .env and add your key."
            )

        self.llm = ChatAnthropic(
            model="claude-sonnet-4-6",
            anthropic_api_key=api_key,
            temperature=0.3,
            max_tokens=1500,
        )

        self._build_vector_stores()

    # ------------------------------------------------------------------
    # Initialisation
    # ------------------------------------------------------------------

    def _build_vector_stores(self) -> None:
        ticket_docs = [
            Document(
                page_content=f"{t['title']}\n{t['description']}",
                metadata={
                    "doc_id": t["id"],
                    "category": t["category"],
                    "resolution": t["resolution"],
                    "severity": t["severity"],
                    "title": t["title"],
                    "source_type": "past_ticket",
                },
            )
            for t in PAST_TICKETS
        ]

        kb_docs = [
            Document(
                page_content=f"{a['title']}\n{a['content']}",
                metadata={
                    "doc_id": a["id"],
                    "category": a["category"],
                    "title": a["title"],
                    "source": a["source"],
                    "source_type": "knowledge_base",
                },
            )
            for a in KNOWLEDGE_BASE
        ]

        self.ticket_store = Chroma.from_documents(
            documents=ticket_docs,
            embedding=self.embeddings,
            collection_name="past_tickets",
            collection_metadata={"hnsw:space": "cosine"},
        )

        self.kb_store = Chroma.from_documents(
            documents=kb_docs,
            embedding=self.embeddings,
            collection_name="knowledge_base",
            collection_metadata={"hnsw:space": "cosine"},
        )

    # ------------------------------------------------------------------
    # Retrieval
    # ------------------------------------------------------------------

    def search_similar_tickets(self, query: str, k: int = 3) -> list:
        """Return [(Document, cosine_distance), ...] for past tickets."""
        return self.ticket_store.similarity_search_with_score(query, k=k)

    def search_knowledge_base(self, query: str, k: int = 3) -> list:
        """Return [(Document, cosine_distance), ...] for KB articles."""
        return self.kb_store.similarity_search_with_score(query, k=k)

    # ------------------------------------------------------------------
    # Confidence scoring
    # ------------------------------------------------------------------

    def calculate_confidence(
        self, ticket_results: list, kb_results: list
    ) -> float:
        """
        Convert cosine distances to a weighted confidence score in [0, 1].

        With hnsw:space=cosine, Chroma returns cosine distance where
        0 = identical vectors and 1 = orthogonal vectors.
        similarity = 1 - distance.

        Ticket matches are weighted 1.3x because they are the closer
        analogy to the incoming ticket than generic KB articles.
        """
        weighted: list[float] = []

        for _, dist in ticket_results[:3]:
            sim = max(0.0, 1.0 - float(dist))
            weighted.append(sim * 1.3)

        for _, dist in kb_results[:3]:
            sim = max(0.0, 1.0 - float(dist))
            weighted.append(sim)

        if not weighted:
            return 0.0

        raw = sum(weighted) / len(weighted)
        return round(min(raw, 1.0), 4)

    # ------------------------------------------------------------------
    # Generation
    # ------------------------------------------------------------------

    def generate_resolution(
        self,
        ticket_text: str,
        similar_tickets: list,
        kb_docs: list,
    ) -> str:
        ticket_context = "\n\n".join(
            f"Past Case {i + 1} [{doc.metadata['severity'].upper()} severity] — "
            f"{doc.metadata['title']}\n"
            f"Issue: {doc.page_content[:300]}\n"
            f"Resolution: {doc.metadata['resolution']}"
            for i, (doc, _) in enumerate(similar_tickets)
        ) or "No similar past cases found."

        kb_context = "\n\n".join(
            f"[{doc.metadata['doc_id']}] {doc.metadata['title']}\n"
            f"Source: {doc.metadata['source']}\n"
            f"{doc.page_content[:500]}"
            for doc, _ in kb_docs
        ) or "No relevant documents found."

        prompt = ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    "You are a senior IT support engineer. "
                    "Analyse the incoming support ticket and provide a clear, numbered, "
                    "step-by-step resolution plan. "
                    "Ground your response in the similar past cases and knowledge base "
                    "documents provided. "
                    "Be specific and actionable. "
                    "At the end add a brief 'References' section that names which past "
                    "cases or KB documents most informed your recommendation.",
                ),
                (
                    "human",
                    "## Incoming Ticket\n{ticket}\n\n"
                    "## Similar Past Cases\n{ticket_context}\n\n"
                    "## Knowledge Base Documents\n{kb_context}\n\n"
                    "Provide the step-by-step resolution.",
                ),
            ]
        )

        chain = prompt | self.llm | StrOutputParser()
        return chain.invoke(
            {
                "ticket": ticket_text,
                "ticket_context": ticket_context,
                "kb_context": kb_context,
            }
        )

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def process_ticket(self, ticket_text: str, n_similar: int = 3) -> dict:
        """
        Full RAG pipeline.

        Returns a dict with keys:
          resolution        – Claude-generated step-by-step text
          similar_tickets   – list of (Document, score) tuples
          kb_docs           – list of (Document, score) tuples
          confidence        – float in [0, 1]
          escalation_needed – bool (True when confidence < ESCALATION_THRESHOLD)
        """
        similar_tickets = self.search_similar_tickets(ticket_text, k=n_similar)
        kb_docs = self.search_knowledge_base(ticket_text, k=3)
        confidence = self.calculate_confidence(similar_tickets, kb_docs)
        resolution = self.generate_resolution(ticket_text, similar_tickets, kb_docs)

        return {
            "resolution": resolution,
            "similar_tickets": similar_tickets,
            "kb_docs": kb_docs,
            "confidence": confidence,
            "escalation_needed": confidence < ESCALATION_THRESHOLD,
        }
