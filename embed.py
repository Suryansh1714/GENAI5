from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore
from load import load_pdf
from split import split_text

load_dotenv()


def build_vector_store(chunks):
    embeddings = GoogleGenerativeAIEmbeddings(
        model="gemini-embedding-001"
    )

    vector_store = InMemoryVectorStore.from_documents(
        documents=chunks,
        embedding=embeddings
    )
    return vector_store

if __name__ == "__main__":
    chunks = split_text(
        load_pdf("/Users/debojitdey./Desktop/GENAI/LEC03/sample.pdf/Graphs-Complete-Course.pdf")
    )