from pypdf import PdfReader
import os


def load_pdfs(folder_path="data/pdfs"):

    documents = []

    for file in os.listdir(folder_path):

        if file.endswith(".pdf"):

            reader = PdfReader(os.path.join(folder_path, file))

            text = ""

            for page in reader.pages:
                text += page.extract_text()

            documents.append({
                "scheme_name": file.replace(".pdf",""),
                "text": text
            })

    return documents