from google import genai
from google.genai import types

from app.core.config import CHAT_MODEL, EMBEDDING_MODEL, GEMINI_API_KEY


def ask_gemini(prompt: str) -> str:
    client = genai.Client(api_key=GEMINI_API_KEY)
    response = client.models.generate_content(model=CHAT_MODEL, contents=prompt)
    return response.text or ""


def embed_texts(texts: list[str]) -> list[list[float]]:
    client = genai.Client(api_key=GEMINI_API_KEY)
    result = client.models.embed_content(
        model=EMBEDDING_MODEL,
        contents=[types.Content(parts=[types.Part.from_text(text=t)]) for t in texts],
        config=types.EmbedContentConfig(output_dimensionality=768),
    )
    return [e.values for e in result.embeddings]


if __name__ == "__main__":
    print(ask_gemini("Explain retrieval-augmented generation in two sentences."))