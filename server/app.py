from flask import Flask, jsonify, request
from flask_cors import CORS
import requests

from config import Config
from rag_service import answer_question

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": Config.CLIENT_ORIGIN}})


@app.get("/api/health")
def health():
  """Confirm that the backend is running."""
  return jsonify(
    {
      "status": "ok",
      "message": "Backend is running.",
    }
  ), 200


@app.post("/api/ask")
def ask_question():
  """Receive a question from the frontend and return an answer with sources."""
  data = request.get_json(silent=True)
  
  if not isinstance(data, dict):
    return jsonify({'error': 'A valid JSON body is required.'}), 400
    
  question = data.get('question')

  if not isinstance(question, str) or not question.strip():
    return jsonify({'error': 'Question is required.'}), 400
  
  question = question.strip()
  
  try:
    result = answer_question(question)
    return jsonify(result), 200
  
  except requests.RequestException:
    app.logger.exception('Model service request failed.')
    
    return jsonify(
      {
        'error': 'The local model service is unavailable.',
        'sources': []
      }
    ), 503
  
  except Exception:
    app.logger.exception('RAG workflow failed.')
    
    return jsonify(
      {
        'error': 'Unable to process the question.',
        'sources': []
      }
    ), 500


if __name__ == "__main__":
  app.run(debug=True, port=5555)
