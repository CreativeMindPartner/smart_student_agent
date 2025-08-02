
from openai import OpenAI
import os

# Initialize OpenAI client
client = OpenAI(api_key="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")
def get_response(prompt):
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a Smart Student Agent Assistant. Provide concise, accurate answers for academic questions, study tips, or text summaries."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=150,
            temperature=0.7
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Error: {str(e)}"

def answer_question(question):
    return get_response(f"Answer this academic question: {question}")

def study_tip():
    return get_response("Provide one practical study tip for students.")

def summarize_text(text):
    return get_response(f"Summarize this text in 2-3 sentences: {text}")

def main():
    print("Smart Student Agent Assistant")
    print("1. Ask an academic question")
    print("2. Get a study tip")
    print("3. Summarize a text passage")
    
    choice = input("Enter choice (1/2/3): ")
    
    if choice == "1":
        question = input("Enter your question: ")
        print("Answer:", answer_question(question))
    elif choice == "2":
        print("Study Tip:", study_tip())
    elif choice == "3":
        text = input("Enter the text to summarize: ")
        print("Summary:", summarize_text(text))
    else:
        print("Invalid choice!")

if __name__ == "__main__":
    main()