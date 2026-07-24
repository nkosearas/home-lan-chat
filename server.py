import os
from datetime import datetime

from flask import Flask, render_template
from flask_socketio import SocketIO, emit

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "home-lan-chat-dev-key")
socketio = SocketIO(app, async_mode="threading")

messages = []  # in-memory only; cleared on restart
MAX_HISTORY = 200


@app.route("/")
def index():
    return render_template("index.html")


@socketio.on("connect")
def handle_connect():
    emit("history", messages)


@socketio.on("send_message")
def handle_send_message(data):
    name = (data.get("name") or "Unknown").strip()[:40]
    text = (data.get("text") or "").strip()
    if not text:
        return
    message = {
        "name": name,
        "text": text,
        "time": datetime.now().strftime("%I:%M %p"),
    }
    messages.append(message)
    del messages[:-MAX_HISTORY]
    emit("new_message", message, broadcast=True)


if __name__ == "__main__":
    socketio.run(app, host="0.0.0.0", port=5000, debug=False)
