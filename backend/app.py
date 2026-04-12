from flask import Flask, request, jsonify
from flask_cors import CORS
from game import NumberGame
from storage import load_data, save_data
from ai_engine import generate_hint, adaptive_difficulty
import random

app = Flask(__name__)

# ✅ ONLY THIS (no after_request)
CORS(app, origins=["http://localhost:5174"])

game = NumberGame()


@app.route("/start", methods=["GET"])
def start():
    global game

    history = load_data()
    max_range = adaptive_difficulty(history)

    game = NumberGame()
    game.number = random.randint(1, max_range)

    return jsonify({
        "message": f"Game started! Guess between 1 and {max_range}"
    })


@app.route("/guess", methods=["POST", "OPTIONS"])
def guess():
    # ✅ THIS IS THE KEY FIX
    if request.method == "OPTIONS":
        return "", 200

    data = request.get_json()

    if not data or "guess" not in data:
        return jsonify({"error": "Invalid input"}), 400

    user_guess = int(data["guess"])
    result = game.guess(user_guess)

    if result == "correct":
        history = load_data()
        history.append({"attempts": game.attempts})
        save_data(history)

        return jsonify({
            "result": "correct",
            "attempts": game.attempts,
            "message": "🎉 You guessed it!"
        })

    hint = generate_hint(user_guess, game.number)

    return jsonify({
        "result": result,
        "hint": hint
    })


@app.route("/stats", methods=["GET"])
def stats():
    return jsonify(load_data())


if __name__ == "__main__":
    app.run(debug=True)