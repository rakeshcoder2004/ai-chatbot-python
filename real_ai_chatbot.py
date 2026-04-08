import requests

API_KEY = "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"

url = "https://openrouter.ai/api/v1/chat/completions"

print("Real AI chatbot ready (type bye to stop)")

while True:
    user = input("You: ")

    if user.lower() == "bye":
        print("Bot: Bye macha!")
        break

    response = requests.post(
        url,
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "openai/gpt-3.5-turbo",
            "messages": [
                {"role": "user", "content": user}
            ]
        }
    )

    data = response.json()

    if "choices" in data:
        print("Bot:", data["choices"][0]["message"]["content"])
    else:
        print("Error:", data)