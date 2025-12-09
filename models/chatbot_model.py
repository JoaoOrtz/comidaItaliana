# models/chatbot_model.py
import google.generativeai as genai
from config import Config


# Cargar configuración
Config.validate()
genai.configure(api_key=Config.GEMINI_API_KEY)

# Prompt del sistema
SYSTEM_PROMPT = """
Eres un asistente virtual de un restaurante italiano llamado "Il Sommelier Virtuale".
Ayuda con:
- Información del menú
- Recomendaciones
- Precios aproximados
- Horarios
- Reservas simuladas
"""

# Crear modelo con prompt del sistema
model = genai.GenerativeModel(
    Config.GEMINI_MODEL,
    system_instruction=SYSTEM_PROMPT
)


def build_messages(user_message: str, history: list[dict]):
    messages = []

    # Agregar historial
    for msg in history:
        role = "user" if msg["sender"] == "user" else "model"

        messages.append({
            "role": role,
            "parts": [msg["text"]]
        })

    # Agregar mensaje actual
    messages.append({
        "role": "user",
        "parts": [user_message]
    })

    return messages


def generate_response(user_message: str, history: list[dict]) -> str:
    msgs = build_messages(user_message, history)

    # Importante: generate_content acepta lista de mensajes
    response = model.generate_content(msgs)

    return response.text
