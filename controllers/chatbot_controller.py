# controllers/chatbot_controller.py
from flask import Blueprint, render_template, request, jsonify
from models.chatbot_model import generate_response

chatbot_bp = Blueprint("chatbot", __name__)


@chatbot_bp.route("/")
def index():
    # Página principal con el chat
    return render_template("index.html")


@chatbot_bp.route("/api/chat", methods=["POST"])
def api_chat():
    data = request.get_json() or {}
    user_message = (data.get("message") or "").strip()
    history = data.get("history") or []

    if not user_message:
        return (
            jsonify({"success": False, "error": "El mensaje no puede estar vacío."}),
            400,
        )

    try:
        assistant_message = generate_response(user_message, history)

        # Opcional: podrías añadir aquí la respuesta al history y devolverlo
        return jsonify(
            {
                "success": True,
                "response": assistant_message,
                "history": history,
            }
        )
    except Exception as e:
        # En producción: loggea e (logging), no lo envies al cliente
        print("Error en /api/chat:", e)
        return (
            jsonify(
                {
                    "success": False,
                    "error": "Ocurrió un error al generar la respuesta.",
                }
            ),
            500,
        )
