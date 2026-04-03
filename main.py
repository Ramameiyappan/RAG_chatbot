from pdf_text_extraction import load_pdf
from making_chunk import chunk_text
from chroma_vector_db import add_data, retrieve
from file_tracker import load_processed_files, save_processed_file
from memory import init_memory, add_user_message, add_bot_message, get_recent_memory

import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY not found in environment variables")
genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-2.5-flash")

def rag_chat():
    print("RAG Chatbot Ready! (type 'exit' to quit)")

    memory = init_memory()
    
    while True:
        query = input("\nYou: ")
        
        if query.lower() == "exit":
            break
        add_user_message(memory, query)
        
        # getting context from vector db for input given
        context = retrieve(query)
        if not context:
            context_text = "No relevant context found in the file so proceed yours."
        else:
            context_text = "\n\n".join(context)
        
        recent_memory = get_recent_memory(memory)
        memory_text = "\n".join([f"{m['role']}: {m['content']}" for m in recent_memory])

        # Create prompt
        prompt = f"""
        You are an NLP expert assistant.
        Instructions:
        - Use CONTEXT as primary source
        - Use MEMORY for follow-up understanding
        - Do NOT hallucinate
        - If answer not in context, say "I don't know"

        Conversation History:
        {memory_text}

        Context:
        {context_text}

        Question:
        {query}
        """

        # request to llm
        try:
            response = model.generate_content(prompt)
            answer = response.text
        except Exception as e:
            answer = "Error generating response"
        print("\nBot:", answer)
        add_bot_message(memory, answer)

if __name__=='__main__':
    # getting file name for rag
    file_name = input("Place the pdf file in file folder then give me the file name withput ext: ")
    file_path = f"./file/{file_name}.pdf"
    if not os.path.exists(file_path):
        print("File not found Note That process pdf file accepted")
        exit()

    processed_files = load_processed_files()
    if file_name in processed_files:
        print("File already processed. Skipping embedding.")
    else:
        print("Processing new file.")
    
        # extracting text from rag file
        file_text = load_pdf(file_path)
    
        # making chunk for extracted file
        chunks = chunk_text(file_text)

        # add data to vector db
        ids = [f"{file_name}_{i}" for i in range(len(chunks))]
        add_data(chunks, ids, file_name)

        save_processed_file(file_name)
        print("File processed and stored.")

    # process rag
    rag_chat()