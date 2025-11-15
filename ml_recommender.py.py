"""
ml_recommender.py
-----------------
Task prioritization engine using simple text embeddings and cosine similarity.

In production this could use SentenceTransformers or TF-IDF vectorizers
to compute semantic importance.
"""

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from typing import List, Dict
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("Recommender")


class TaskRecommender:
    """Recommends task priorities based on semantic similarity."""

    def _init_(self) -> None:
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.task_texts: List[str] = []
        self.tfidf_matrix = None

    def fit(self, tasks: List[Dict[str, str]]) -> None:
        """Learn TF-IDF representation of existing tasks."""
        self.task_texts = [t["title"] + " " + (t["description"] or "") for t in tasks]
        if not self.task_texts:
            logger.warning("No tasks to fit.")
            return
        self.tfidf_matrix = self.vectorizer.fit_transform(self.task_texts)
        logger.info("Fitted TF-IDF on %d tasks", len(self.task_texts))

    def score_new_task(self, new_task: str) -> float:
        """Compute similarity of a new task to existing ones."""
        if self.tfidf_matrix is None:
            logger.warning("Model not fitted yet. Returning default priority 0.5")
            return 0.5
        new_vec = self.vectorizer.transform([new_task])
        sims = cosine_similarity(new_vec, self.tfidf_matrix).flatten()
        score = float(np.mean(sims))
        logger.debug("Similarity score: %.3f", score)
        return round(score, 3)

    def rank_tasks(self, tasks: List[Dict[str, str]]) -> List[Dict[str, str]]:
        """Return tasks sorted by priority."""
        for t in tasks:
            t["priority"] = self.score_new_task(t["title"] + " " + (t["description"] or ""))
        return sorted(tasks, key=lambda x: x["priority"], reverse=True)