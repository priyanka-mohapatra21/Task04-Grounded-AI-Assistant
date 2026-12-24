
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class KnowledgeBase:

    def __init__(self, file_path):
        self.file_path = file_path
        self.documents = []
        self.vectorizer = TfidfVectorizer()
        self.document_vectors = None

        self.load_knowledge()

    def load_knowledge(self):
        with open(self.file_path, "r", encoding="utf-8") as file:
            content = file.read()

        self.documents = [
            paragraph.strip()
            for paragraph in content.split("\n\n")
            if paragraph.strip()
        ]

        if self.documents:
            self.document_vectors = self.vectorizer.fit_transform(
                self.documents
            )

    def search(self, question):
        if not self.documents:
            return None, 0.0

        question_vector = self.vectorizer.transform([question])

        similarities = cosine_similarity(
            question_vector,
            self.document_vectors
        )[0]

        best_index = similarities.argmax()
        best_score = float(similarities[best_index])

        return self.documents[best_index], best_score
