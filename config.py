from dotenv import load_dotenv
import os

load_dotenv()

GIGACHAT_CREDENTIALS = os.getenv("GIGACHAT_CREDENTIALS")

MODEL = "GigaChat-2"

VERIFY_SSL_CERTS = False

MAX_SCENE_RETRIES = 5

TEMPERATURE = 0.8