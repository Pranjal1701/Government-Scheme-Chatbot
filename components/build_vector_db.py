import os
import pickle
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
from tqdm import tqdm

from components.metadata_extractor import extract_metadata

MODEL_NAME = "all-MiniLM-L6-v2"
VECTOR_STORE_PATH = "vector_store"


def extract_text_from_pdf(pdf_path):
    """
    Extract full text from PDF
    """
    reader = PdfReader(pdf_path)
    text = ""

    for page in reader.pages:
        content = page.extract_text()
        if content:
            text += content + "\n"

    return text


def chunk_text(text, chunk_size=500, overlap=100):
    """
    Split text into chunks for embedding
    """
    chunks = []
    start = 0

    while start < len(text):

        end = start + chunk_size
        chunk = text[start:end]

        chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


def load_pdfs(pdf_folder="data/pdfs"):

    documents = []

    pdf_files = [f for f in os.listdir(pdf_folder) if f.endswith(".pdf")]

    for pdf_file in tqdm(pdf_files, desc="Processing PDFs"):

        path = os.path.join(pdf_folder, pdf_file)

        text = extract_text_from_pdf(path)

        metadata = extract_metadata(text)

        documents.append({
            "text": text,
            "scheme_name": pdf_file.replace(".pdf", ""),
            "metadata": metadata
        })

    return documents


def build_vector_database():

    print("Loading embedding model...")
    model = SentenceTransformer(MODEL_NAME)

    print("Loading scheme PDFs...")
    documents = load_pdfs()

    print(f"Total chunks created: {len(documents)}")

    texts = [doc["text"] for doc in documents]

    print("Generating embeddings...")
    embeddings = model.encode(texts, show_progress_bar=True)

    embeddings = np.array(embeddings).astype("float32")

    dimension = embeddings.shape[1]

    print("Creating FAISS index...")
    index = faiss.IndexFlatL2(dimension)

    index.add(embeddings)

    os.makedirs(VECTOR_STORE_PATH, exist_ok=True)

    print("Saving vector database...")

    faiss.write_index(index, f"{VECTOR_STORE_PATH}/scheme_index.faiss")

    with open(f"{VECTOR_STORE_PATH}/documents.pkl", "wb") as f:
        pickle.dump(documents, f)

    print("Vector database built successfully!")


if __name__ == "__main__":
    build_vector_database()