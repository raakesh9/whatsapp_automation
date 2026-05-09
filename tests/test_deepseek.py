import os

import openai


def _build_client() -> openai.OpenAI:
    api_key = os.getenv("DEEPSEEK_API_KEY")
    if not api_key:
        raise RuntimeError("Set the DEEPSEEK_API_KEY environment variable before running this sample.")
    return openai.OpenAI(api_key=api_key, base_url="https://api.deepseek.com")


def chat_with_deepseek(client: openai.OpenAI, user_input: str) -> str:
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": user_input},
        ],
        stream=False
    )
    return response.choices[0].message.content


def main():
    client = _build_client()
    print("DeepSeek Chatbot (type 'exit' to quit)\n")
    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            print("Goodbye!")
            break
        response = chat_with_deepseek(client, user_input)
        print(f"DeepSeek: {response}\n")


if __name__ == "__main__":
    main()
