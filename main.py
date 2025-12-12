from ollama import Client

client = Client()

def chat_with_ai(prompt):
    response = client.chat(
        model="phi3",
        messages=[
            {"role": "system", "content": "Respond in short, direct sentences. No explanations unless asked."},
            {"role": "user", "content": prompt}
        ]
    )
    return response["message"]["content"].strip()


if __name__ == "__main__":
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["quit", "exit", "bye"]:
            break

        response = chat_with_ai(user_input)
        print("Chatbot: ", response)
