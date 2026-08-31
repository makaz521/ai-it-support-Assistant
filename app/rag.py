from pathlib import Path
import re
import math
from collections import Counter


DOCUMENTS_DIR = Path(__file__).parent / "documents"


def load_text_files():
    documents = []

    for file_path in DOCUMENTS_DIR.glob("*.txt"):
        text = file_path.read_text(
            encoding="utf-8"
        )

        documents.append({
            "filename": file_path.name,
            "text": text
        })

    return documents


def split_text(text):
    """Split knowledge base by IT support sections."""

    sections = re.split(
        r"\n(?=[A-Z][A-Z ]+\n)",
        text.strip()
    )

    chunks = []

    for section in sections:

        section = section.strip()

        if section:
            chunks.append(section)

    return chunks


def tokenize(text):
    return re.findall(
        r"\b[a-zA-Z0-9]+\b",
        text.lower()
    )


def similarity(query, text):

    query_words = Counter(
        tokenize(query)
    )

    text_words = Counter(
        tokenize(text)
    )

    if not query_words or not text_words:
        return 0.0

    common_words = (
        set(query_words)
        & set(text_words)
    )

    score = 0

    for word in common_words:
        score += min(
            query_words[word],
            text_words[word]
        )

    return score / math.sqrt(
        sum(query_words.values())
        * sum(text_words.values())
    )


def build_knowledge_base():

    documents = load_text_files()

    if not documents:
        raise ValueError(
            "No TXT documents found in app/documents."
        )

    chunks = []

    for document in documents:

        sections = split_text(
            document["text"]
        )

        for section in sections:

            chunks.append({
                "text": section,
                "filename": document["filename"]
            })

    print(
        f"Loaded {len(documents)} document(s)."
    )

    print(
        f"Created {len(chunks)} knowledge sections."
    )

    print(
        "Local knowledge base ready."
    )

    return {
        "chunks": chunks
    }


def search_knowledge_base(
    query,
    knowledge_base,
    k=3
):

    scored = []

    for chunk in knowledge_base["chunks"]:

        score = similarity(
            query,
            chunk["text"]
        )

        scored.append({
            "text": chunk["text"],
            "filename": chunk["filename"],
            "score": score
        })

    scored.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return scored[:k]