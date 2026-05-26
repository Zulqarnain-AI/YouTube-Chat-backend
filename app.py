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
        print(f"[1] Fetching transcript for: {url}")
        transcript = fetch_transcript(url)
        print(f"[2] Transcript length: {len(transcript)} chars")
        
        vectorstore = build_vectorstore(transcript)
        print("[3] Vectorstore built successfully")
        
        sessions[url] = vectorstore
        return jsonify({"message": "Video loaded successfully"})
    except Exception as e:
        import traceback
        print("ERROR:", traceback.format_exc())   # full trace in Render logs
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