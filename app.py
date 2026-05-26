from flask import Flask, request, jsonify
from flask_cors import CORS
from rag.transcript import fetch_trainscript
from rag.embeddings import build_vectorestore
from rag.retriever import answer_question

app = Flask(__name__)
CORS(app,resources={r"/*": {"origins": "http://localhost:5173"}})

# In-memory store (keyed by video URL)
sessions = {}

@app.route("/load", methods=["POST"])
def load_video():
    url = request.json.get("url")
    if not url:
        return jsonify({"error": "No URL provided"}), 400
    try:
        transcript = fetch_transcript(url)
        vectorstore = build_vectorstore(transcript)
        sessions[url] = vectorstore
        return jsonify({"message": "Video loaded successfully"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/chat", methods=["POST"])
def chat():
    url = request.json.get("url")
    question = request.json.get("question")
    vectorstore = sessions.get(url)
    if not vectorstore:
        return jsonify({"error": "Video not loaded yet"}), 400
    answer = answer_question(vectorstore, question)
    return jsonify({"answer": answer})

if __name__ == "__main__":
    app.run(debug=True)