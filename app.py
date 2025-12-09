# app.py
from flask import Flask
from config import Config
from controllers.chatbot_controller import chatbot_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # ⬇️ ESTA ES LA LÍNEA QUE TE FALTABA ⬇️
    app.register_blueprint(chatbot_bp)

    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
