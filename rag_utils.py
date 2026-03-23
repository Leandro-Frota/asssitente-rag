import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS

class RAGUtils:
    def __init__(self,pdf_paths, api_key):

        self.api_key = api_key

        docs=[]
        for path in pdf_paths:
            if os.path.exists(path):
                loader = PyPDFLoader(path)
                docs.extend(loader.load())
            else:
                print(f"Arquivo {path} não encontrado.")
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=600, chunk_overlap=200)

        split = text_splitter.split_documents(docs)

        emmbeddings = GoogleGenerativeAIEmbeddings(
            model="gemini-2.5-flash",
            api_key=self.api_key
        )

        self.vectorstore = FAISS.from_documents(
            documents=split,
            embeddings=emmbeddings)

        self.retriever = self.vectorstore.as_retriever(search_kwargs={"k": 3})
        print("RAGUtils inicializado com sucesso.")

    def buscar_contexto(self, query):
        docs = self.retriever.invoke(query)
        return "\n\n".join([doc.page_content for doc in docs])