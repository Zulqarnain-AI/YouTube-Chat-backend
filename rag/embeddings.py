from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

def build_vectorestore(text):
    splitter = RecursiveCharacterTextSplitter(chunk_size = 500,chunk_overlap = 50)
    chunks = splitter.create_documents([text])
    embeddings = HuggingFaceEmbeddings(
        model_name = "sentence-transformers/all-MiniLM-L6-v2"
    )
    vectorstore = FAISS.from_documents(chunks,embeddings)
    return vectorstore

