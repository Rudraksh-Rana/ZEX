import os
from dotenv import load_dotenv
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.llms import Ollama
from langchain_community.vectorstores import FAISS
from langchain_core.runnables import RunnablePassthrough, RunnableLambda
from langchain_core.prompts import ChatPromptTemplate
from config import (
    CHUNK_SIZE,
    CHUNK_OVERLAP,
    LLM_TEMPERATURE,
    MAX_RETRIEVAL_DOCS,
    FAISS_INDEX_PATH,
)

load_dotenv()


class RagPipeline:
    def __init__(self):
        try:
            self.embeddings = OllamaEmbeddings(model="orca-mini")
            self.llm = Ollama(model="orca-mini", temperature=LLM_TEMPERATURE)
        except Exception as e:
            raise ValueError(
                "Could not connect to Ollama. Make sure to:\n"
                "1. Download Ollama from https://ollama.ai\n"
                "2. Run: ollama pull mistral\n"
                "3. Run: ollama serve --cpu-only\n"
                f"Error: {str(e)}"
            )
        self.vectorstore = None
        self.qa_chain = None
        self.retriever = None

    def process_pdf(self, pdf_file) -> str:
        pdf_reader = PdfReader(pdf_file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text()

        if not text or text.strip() == "":
            raise ValueError(
                "This PDF appears to be scanned or image-based. "
                "Please upload a text-based PDF."
            )

        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP
        )
        chunks = text_splitter.split_text(text)

        self.vectorstore = FAISS.from_texts(chunks, self.embeddings)
        self.vectorstore.save_local(FAISS_INDEX_PATH)

        self.retriever = self.vectorstore.as_retriever(
            search_kwargs={"k": MAX_RETRIEVAL_DOCS}
        )

        system_prompt = """You are a helpful assistant. Answer ONLY using the provided context from the document. If the answer is not in the context, say exactly: 'I couldn't find that in the document.' Do not make up or infer information.

Context: {context}

Question: {question}"""

        prompt = ChatPromptTemplate.from_template(system_prompt)

        def format_docs(docs):
            return "\n\n".join(doc.page_content for doc in docs)

        def format_context(d):
            return {
                "context": format_docs(d["context"]),
                "question": d["question"]
            }

        self.qa_chain = (
            {
                "context": self.retriever | RunnableLambda(format_docs),
                "question": RunnablePassthrough()
            }
            | RunnableLambda(format_context)
            | prompt
            | self.llm
        )

        self.source_retriever = self.retriever

        return f"PDF processed successfully! Created {len(chunks)} chunks."

    def ask(self, question: str) -> dict:
        if self.qa_chain is None:
            raise RuntimeError(
                "No PDF has been processed yet. Please upload a document first."
            )

        answer = self.qa_chain.invoke(question)
        sources = [doc.page_content for doc in self.source_retriever.invoke(question)]

        return {"answer": answer, "sources": sources}

    def is_ready(self) -> bool:
        return self.qa_chain is not None
