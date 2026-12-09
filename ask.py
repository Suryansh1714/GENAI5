import os
import dotenv import load_dotenv
from lamgchain_google_genai import GoogleGenerativeAI
from load import load_pdf
from split import split_text
from embed import build_vector_store
from retrieve import retrieve


load_dotenv()
llm = GoogleGenerativeAI(model="gemini-1.5-turbo")

def ask(question,context):
    prompt = f("answer from the context.context: {context}.question: {question}")
    answer = llm.Invoke(prompt)
    return answer.content

if __name__ == "__main__":
    text = load_pdf("/Users/debojitdey./Desktop/GENAI/LEC03/sample.pdf/Graphs-Complete-Course.pdf")
    texts = split_text(text)
    store = build_vector_store(texts)
    print("Chat with your PDF: type 'exit' to quit.")
while True:
    question = input("question:")
    if question.lower() == "exit":
        break
    print(ask(question, retrieve(store,question)))
