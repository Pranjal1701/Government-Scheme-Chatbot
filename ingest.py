from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader, CSVLoader, JSONLoader
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain.text_splitter import RecursiveCharacterTextSplitter

def ingest_data():
    data_dir = Path("./data")
    all_docs = []

    # Load PDFs
    pdf_dir = data_dir / "pdf"
    if pdf_dir.exists():
        for pdf in pdf_dir.glob("*.pdf"):
            loader = PyPDFLoader(str(pdf))
            all_docs.extend(loader.load())
        print(f"📄 Loaded {len(all_docs)} docs from PDFs")

    # Load CSVs
    csv_dir = data_dir / "csv"
    if csv_dir.exists():
        for csv in csv_dir.glob("*.csv"):
            loader = CSVLoader(str(csv))
            all_docs.extend(loader.load())
        print(f"📊 Loaded total {len(all_docs)} docs after CSVs")

    # Load JSONs
    json_dir = data_dir / "json"
    if json_dir.exists():
        for json_file in json_dir.glob("*.json"):
            loader = JSONLoader(
                    str(json_file),
                    jq_schema=".",
                    text_content=False   # 👈 this fixes the dict issue
                )

            all_docs.extend(loader.load())
        print(f"🗂️ Loaded total {len(all_docs)} docs after JSONs")

    if not all_docs:
        print("⚠️ No documents found in data folder. Please add PDFs/CSVs/JSONs.")
        return

     # ✅ Split text into smaller chunks
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,   # length of each chunk
        chunk_overlap=100 # keeps some context overlap
    )
    split_docs = text_splitter.split_documents(all_docs)
    print(f"✂️ Split into {len(split_docs)} chunks of text")


    # Setup embeddings
    embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/all-mpnet-base-v2")

    # Create Chroma Vector DB
    persist_dir = "./components/vector_db"
    vector_store = Chroma.from_documents(
        split_docs,
        embedding,
        persist_directory=persist_dir
    )
    vector_store.persist()

    print(f"✅ Ingested {len(all_docs)} split documents into vector store at {persist_dir}")

if __name__ == "__main__":
    ingest_data()
