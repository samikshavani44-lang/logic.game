import random
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),   # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),   # columns
    (0, 4, 8), (2, 4, 6),              # diagonals
]


def check_winner(board):
    """Return (winner, line) or (None, None)."""
    for a, b, c in WIN_LINES:
        if board[a] and board[a] == board[b] == board[c]:
            return board[a], [a, b, c]
    return None, None


def minimax(board, player, ai, human):
    winner, _ = check_winner(board)
    if winner == ai:
        return 1
    if winner == human:
        return -1
    if all(board):
        return 0

    scores = []
    for i in range(9):
        if not board[i]:
            board[i] = player
            nxt = human if player == ai else ai
            scores.append(minimax(board, nxt, ai, human))
            board[i] = ""
    return max(scores) if player == ai else min(scores)


def best_move(board, ai="O", human="X", difficulty="hard"):
    empty = [i for i in range(9) if not board[i]]
    if not empty:
        return None

    # Easy mode: sometimes play randomly
    if difficulty == "easy" and random.random() < 0.6:
        return random.choice(empty)

    best_score, best_idx = -2, None
    random.shuffle(empty)
    for i in empty:
        board[i] = ai
        score = minimax(board, human, ai, human)
        board[i] = ""
        if score > best_score:
            best_score, best_idx = score, i
    return best_idx


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/ai-move", methods=["POST"])
def ai_move():
    data = request.get_json(force=True)
    board = data.get("board", [""] * 9)
    difficulty = data.get("difficulty", "hard")

    if len(board) != 9 or any(c not in ("", "X", "O") for c in board):
        return jsonify(error="Invalid board"), 400

    move = best_move(board, difficulty=difficulty)
    return jsonify(move=move)


if __name__ == "__main__":
    app.run(debug=True)