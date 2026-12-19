import random
from flask import Flask, render_template, jsonify

app = Flask(__name__)

EMOJIS = ["🚀", "🐱", "🍕", "🎸", "🌈", "🦄", "🍩", "⚽"]


def build_deck():
    """Return a shuffled deck containing each emoji twice."""
    deck = EMOJIS * 2
    random.shuffle(deck)
    return deck


@app.route("/")
def index():
    return render_template("index.html", deck=build_deck())


@app.route("/api/new-game")
def new_game():
    return jsonify(deck=build_deck())


if __name__ == "__main__":
    app.run(debug=True)