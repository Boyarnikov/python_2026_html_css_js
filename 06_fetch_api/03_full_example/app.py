from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

# Хранилище в памяти — сбрасывается при перезапуске сервера
comments = []


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/comments", methods=["GET"])
def get_comments():
    return jsonify(comments)


@app.route("/api/comments", methods=["POST"])
def add_comment():
    data = request.get_json()
    if not data or not data.get("text", "").strip():
        return jsonify({"error": "Комментарий не может быть пустым"}), 400

    comment = {
        "id":     len(comments) + 1,
        "author": data.get("author", "").strip() or "Аноним",
        "text":   data["text"].strip(),
    }
    comments.append(comment)
    return jsonify(comment), 201


@app.route("/api/comments/<int:comment_id>", methods=["DELETE"])
def delete_comment(comment_id):
    global comments
    original_len = len(comments)
    comments = [c for c in comments if c["id"] != comment_id]
    if len(comments) == original_len:
        return jsonify({"error": "Комментарий не найден"}), 404
    return "", 204


if __name__ == "__main__":
    app.run(debug=True)
