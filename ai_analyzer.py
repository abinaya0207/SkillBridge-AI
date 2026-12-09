
import re
from threading import Lock

_model = None
_model_lock = Lock()
_inference_lock = Lock()


def load_model():
    global _model
    with _model_lock:
        if _model is None:
            import onnxruntime as ort
            from tokenizers import Tokenizer
            from huggingface_hub import hf_hub_download
            repo = "sentence-transformers/all-MiniLM-L6-v2"
            tokenizer = Tokenizer.from_file(hf_hub_download(repo, "tokenizer.json"))
            tokenizer.enable_truncation(max_length=256)
            tokenizer.enable_padding(pad_id=0, pad_token="[PAD]")
            options = ort.SessionOptions()
            options.intra_op_num_threads = 1
            options.inter_op_num_threads = 1
            options.enable_cpu_mem_arena = False
            options.enable_mem_pattern = False
            model_path = hf_hub_download(repo, "onnx/model_quint8_avx2.onnx")
            session = ort.InferenceSession(model_path, sess_options=options,
                                           providers=["CPUExecutionProvider"])
            _model = (tokenizer, session)
        return _model


def clean_text(text):

    text = text.lower()

    text = re.sub(r"\s+", " ", text)

    return text.strip()


def calculate_tfidf_similarity(resume_text, jd_text):

    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity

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

    import numpy as np
    from sklearn.metrics.pairwise import cosine_similarity

    resume_chunks = split_text(resume_text)
    jd_chunks = split_text(jd_text)
    if not resume_chunks or not jd_chunks:
        raise ValueError("Both texts must contain words.")

    tokenizer, session = load_model()

    def encode(chunks):
        vectors = []
        for chunk in chunks:
            item = tokenizer.encode(chunk)
            inputs = {
                "input_ids": np.array([item.ids], dtype=np.int64),
                "attention_mask": np.array([item.attention_mask], dtype=np.int64),
                "token_type_ids": np.array([item.type_ids], dtype=np.int64),
            }
            feed = {x.name: inputs[x.name] for x in session.get_inputs()}
            hidden = session.run(None, feed)[0]
            mask = inputs["attention_mask"][..., None]
            pooled = (hidden * mask).sum(axis=1) / np.maximum(mask.sum(axis=1), 1)
            pooled /= np.maximum(np.linalg.norm(pooled, axis=1, keepdims=True), 1e-12)
            vectors.append(pooled[0].astype(np.float32))
        return np.stack(vectors)

    with _inference_lock:
        resume_embeddings = encode(resume_chunks)
        jd_embeddings = encode(jd_chunks)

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
