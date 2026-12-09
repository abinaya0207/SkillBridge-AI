
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer
from functools import lru_cache
import numpy as np
import re


@lru_cache(maxsize=1)
def load_model():

    return SentenceTransformer(
        "all-MiniLM-L6-v2",
        device="cpu"
    )


def clean_text(text):

    text = text.lower()

    text = re.sub(r"\s+", " ", text)

    return text.strip()


def calculate_tfidf_similarity(resume_text, jd_text):

    documents = [
        clean_text(resume_text),
        clean_text(jd_text)
    ]

    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2)
    )

    try:

        vectors = vectorizer.fit_transform(documents)

        similarity = cosine_similarity(
            vectors[0:1],
            vectors[1:2]
        )[0][0]

        return round(float(similarity) * 100, 2)

    except ValueError:

        return 0.0


def split_text(text, chunk_size=100):

    words = text.split()

    chunks = []

    for i in range(0, len(words), chunk_size):

        chunk = " ".join(
            words[i:i + chunk_size]
        )

        chunks.append(chunk)

    return chunks


def calculate_semantic_similarity(resume_text, jd_text):

    model = load_model()

    resume_chunks = split_text(resume_text)

    jd_chunks = split_text(jd_text)

    resume_embeddings = model.encode(
        resume_chunks,
        normalize_embeddings=True
    )

    jd_embeddings = model.encode(
        jd_chunks,
        normalize_embeddings=True
    )

    similarities = cosine_similarity(
        jd_embeddings,
        resume_embeddings
    )

    best_matches = np.max(
        similarities,
        axis=1
    )

    score = float(np.mean(best_matches))

    score = max(0.0, min(1.0, score))

    return round(score * 100, 2)


def analyze_ai(resume_text, jd_text):

    tfidf_score = calculate_tfidf_similarity(
        resume_text,
        jd_text
    )

    semantic_score = None
    semantic_error = None

    try:

        semantic_score = calculate_semantic_similarity(
            resume_text,
            jd_text
        )

    except Exception:

        semantic_error = (
            "Semantic analysis is currently unavailable. "
            "Check the model installation and internet connection."
        )

    if semantic_score is None:

        summary = (
            "Keyword similarity is available, but "
            "semantic analysis could not be completed."
        )

    elif semantic_score >= 75:

        summary = (
            "Your resume shows strong contextual "
            "similarity to the job description. "
            "Review the missing skills to improve alignment."
        )

    elif semantic_score >= 50:

        summary = (
            "Your resume shows moderate contextual "
            "similarity to the job description. "
            "Focus on relevant skills and practical projects."
        )

    else:

        summary = (
            "Your resume shows limited contextual "
            "similarity to the job description. "
            "Consider developing more role-specific skills."
        )

    return {
        "tfidf_score": tfidf_score,
        "semantic_score": semantic_score,
        "summary": summary,
        "semantic_error": semantic_error
    }
