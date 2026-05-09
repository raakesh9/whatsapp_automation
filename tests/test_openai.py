import os

from openai_tools import GPTClient


def main():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("Set the OPENAI_API_KEY environment variable before running this sample.")

    client = GPTClient(api_key=api_key)
    response = client.get_response("Write a warm welcome message for a new member joining a WhatsApp group.")
    print(response)


if __name__ == "__main__":
    main()
