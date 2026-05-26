from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS
import os
def build_vectorestore(text):
    splitter = RecursiveCharacterTextSplitter(chunk_size = 500,chunk_overlap = 50)
    chunks = splitter.create_documents([text])
    embeddings = GoogleGenerativeAIEmbeddings(
        model="models/embedding-001",
        google_api_key=os.getenv("GOOGLE_API_KEY")
    )
    vectorstore = FAISS.from_documents(chunks,embeddings)
    return vectorstore

