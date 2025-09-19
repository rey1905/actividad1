import os
import random
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

OPTIONS = ["piedra", "papel", "tijera"]

def decide(player, computer):
    if player == computer:
        return "empate"
    wins = {
        "piedra": "tijera",
        "tijera": "papel",
        "papel": "piedra"
    }
    return "gana" if wins[player] == computer else "pierde"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/play", methods=["POST"])
def play():
    data = request.get_json() or {}
    player = (data.get("choice") or "").strip().lower()
    if player not in OPTIONS:
        return jsonify({"error": "Opción inválida. Elige: piedra, papel o tijera."}), 400

    computer = random.choice(OPTIONS)
    result = decide(player, computer)

    if result == "empate":
        message = f"Empate — ambos eligieron {player}."
    elif result == "gana":
        message = f"¡Ganaste! {player.capitalize()} vence a {computer}."
    else:
        message = f"Perdiste — {computer.capitalize()} vence a {player}."

    return jsonify({
        "player": player,
        "computer": computer,
        "result": result,
        "message": message
    })

if __name__ == "__main__":
    port = int(os.getenv("PORT", 8000))
    app.run(host="0.0.0.0", port=port)
