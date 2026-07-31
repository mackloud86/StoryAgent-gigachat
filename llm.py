from gigachat import GigaChat

from config import (
    GIGACHAT_CREDENTIALS,
    VERIFY_SSL_CERTS,
    MODEL,
    TEMPERATURE
)


class LLM:
    def __init__(self):
        self.client = GigaChat(
            credentials=GIGACHAT_CREDENTIALS,
            verify_ssl_certs=VERIFY_SSL_CERTS
        )

    def ask(
        self,
        system_prompt: str,
        user_prompt: str
    ) -> str:

        response = self.client.chat({
            "model": MODEL,
            "temperature": TEMPERATURE,
            "messages": [
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": user_prompt
                }
            ]
        })

        return response.choices[0].message.content