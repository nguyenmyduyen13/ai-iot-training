import requests
import time

API_KEY = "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"

URL = "https://openrouter.ai/api/v1/chat/completions"

MODEL = "openrouter/auto"


def ask_ai(prompt):

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    body = {

        "model": MODEL,

        "messages": [

            {
                "role": "user",
                "content": prompt
            }

        ]

    }

    retry = 3

    while retry:

        try:

            response = requests.post(
                URL,
                headers=headers,
                json=body,
                timeout=30
            )

            response.raise_for_status()

            data = response.json()

            return data["choices"][0]["message"]["content"]

        except Exception:

            retry -= 1

            time.sleep(2)

    return "⚠️ Chatbot is unavailable."