import faiss
import pickle
import numpy as np
from sentence_transformers import SentenceTransformer


MODEL_NAME = "all-MiniLM-L6-v2"

INDEX_PATH = "vector_store/scheme_index.faiss"
DOC_PATH = "vector_store/documents.pkl"


class SchemeRetriever:

    def __init__(self):

        self.model = SentenceTransformer(MODEL_NAME)
        self.index = faiss.read_index(INDEX_PATH)

        with open(DOC_PATH, "rb") as f:
            self.documents = pickle.load(f)

    # ----------------------------------
    # METADATA FILTERING (HARD FILTERS ONLY)
    # ----------------------------------

    def metadata_filter(self, profile):

        filtered_docs = []

        for doc in self.documents:
            meta = doc["metadata"]

            # 🔴 STATE (STRICT)
            scheme_state = meta.get("state", "All").lower()
            user_state = profile["state"].lower()

            if scheme_state != "all" and scheme_state != user_state:
                continue

            # 🔴 DISABILITY
            if meta.get("disability_required") and not profile["disability"]:
                continue

            # 🔴 BPL
            if meta.get("bpl_required") and not profile["bpl_card"]:
                continue

            # 🔴 RURAL
            if meta.get("rural_required") and not profile["rural"]:
                continue

            # 🔴 INCOME
            if meta.get("income_max"):
                if profile["income"] > meta["income_max"]:
                    continue

            # 🔴 AGE
            if meta.get("min_age"):
                if profile["age"] < meta["min_age"]:
                    continue

            filtered_docs.append(doc)

        return filtered_docs

    # ----------------------------------
    # BUILD QUERY (STATE AWARE)
    # ----------------------------------

    def build_query(self, profile):

        return f"""
        Government welfare schemes in {profile['state']} India.

        Age: {profile['age']}
        Gender: {profile['gender']}
        Category: {profile['category']}
        Income: {profile['income']}
        Rural: {profile['rural']}
        Disability: {profile['disability']}
        BPL: {profile['bpl_card']}
        Education: {profile['education_level']}
        """

    # ----------------------------------
    # VECTOR SEARCH
    # ----------------------------------

    def search(self, profile, top_k=8):

        # Step 1: filter docs
        filtered_docs = self.metadata_filter(profile)

        if not filtered_docs:
            return []

        # Step 2: query embedding
        query = self.build_query(profile)
        query_embedding = self.model.encode([query])
        query_embedding = np.array(query_embedding).astype("float32")

        # Step 3: doc embeddings
        texts = [doc["text"] for doc in filtered_docs]
        doc_embeddings = self.model.encode(texts)
        doc_embeddings = np.array(doc_embeddings).astype("float32")

        # Step 4: FAISS search
        temp_index = faiss.IndexFlatL2(doc_embeddings.shape[1])
        temp_index.add(doc_embeddings)

        distances, indices = temp_index.search(query_embedding, top_k)

        results = []

        for pos, idx in enumerate(indices[0]):
            if idx < len(filtered_docs):
                doc = filtered_docs[idx]
                doc["vector_score"] = float(distances[0][pos])
                results.append(doc)

        return results