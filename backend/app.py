from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import torch
from transformers import BertTokenizer, BertForSequenceClassification
import requests
import random

app = Flask(__name__)
CORS(app)  # Allow React to communicate with this server
# --- CONFIG ---
API_KEY = "1d485f2a40257d4c50c2c13f44de8dcc"  # <--- PASTE YOUR KEY
# Use absolute path to the model_files directory so transformers
# recognizes it as a local path rather than a repo id
MODEL_PATH = os.path.join(os.path.dirname(__file__), "model_files")

# --- LOAD MODEL (Global) ---
print("Loading AI Model...")
try:
    model = BertForSequenceClassification.from_pretrained(MODEL_PATH, local_files_only=True)
    tokenizer = BertTokenizer.from_pretrained(MODEL_PATH, local_files_only=True)
    label_map_inv = {0: 'happy', 1: 'sad', 2: 'anger', 3: 'energy', 4: 'calm'}
    print("Model Loaded!")
except Exception as e:
    print("Model load failed:", e)
    model = None
    tokenizer = None
    label_map_inv = {0: 'happy', 1: 'sad', 2: 'anger', 3: 'energy', 4: 'calm'}


def get_mood_from_bert(text):
    if model is None or tokenizer is None:
        return 'calm'
    inputs = tokenizer(text, return_tensors="pt", truncation=True, padding=True, max_length=64)
    outputs = model(**inputs)
    probs = outputs.logits.softmax(dim=1)
    pred_label_idx = torch.argmax(probs).item()
    return label_map_inv[pred_label_idx]


def fetch_songs_from_lastfm(mood):
    tag_mapping = {
        'happy': 'happy', 'sad': 'sad', 'anger': 'industrial metal', 'energy': 'high energy', 'calm': 'ambient'
    }
    tag = tag_mapping.get(mood, 'pop')
    url = f"http://ws.audioscrobbler.com/2.0/?method=tag.gettoptracks&tag={tag}&api_key={API_KEY}&format=json&limit=50"
    try:
        response = requests.get(url)
        data = response.json()
        tracks = []
        for item in data.get('tracks', {}).get('track', []):
            img = "https://placehold.co/200x200/1a1a1a/FFF?text=Music"
            if 'image' in item and len(item['image']) > 2 and item['image'][2].get('#text'):
                img = item['image'][2]['#text']

            tracks.append({
                'name': item.get('name'),
                'artist': item.get('artist', {}).get('name'),
                'url': item.get('url'),
                'image': img
            })
        count = min(6, len(tracks))
        if count == 0:
            return []
        return random.sample(tracks, k=count)
    except Exception as e:
        print(e)
        return []


@app.route('/recommend', methods=['POST'])
def recommend():
    data = request.json
    user_text = data.get('text', '')

    if not user_text:
        return jsonify({"error": "No text provided"}), 400

    mood = get_mood_from_bert(user_text)
    songs = fetch_songs_from_lastfm(mood)

    return jsonify({
        "mood": mood,
        "songs": songs
    })


if __name__ == '__main__':
    app.run(debug=True, port=5000)
