import openai

# Initialize the client with your API Key
client = openai.OpenAI(api_key="YOUR_OPENAI_API_KEY")

def start_chat():
    print("Chatbot initialized. Type 'quit' to exit.")
    
    # This list stores the conversation history so the bot 'remembers'
    messages = [{"role": "system", "content": "You are a helpful assistant."}]

    while True:
        user_input = input("You: ")
        if user_input.lower() == "quit":
            break

        # Add user message to history
        messages.append({"role": "user", "content": user_input})

        # Get response from the model
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=messages
        )

        chat_response = response.choices[0].message.content
        print(f"Bot: {chat_response}")

        # Add bot response to history
        messages.append({"role": "assistant", "content": chat_response})

if __name__ == "__main__":
    start_chat()