# 🎵 Mood Music App - VIBE CHECK

An AI-powered music recommendation app that analyzes your mood from text and suggests songs that match how you're feeling.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![React](https://img.shields.io/badge/React-19-61DAFB)
![Flask](https://img.shields.io/badge/Flask-3.x-black)
![Transformers](https://img.shields.io/badge/🤗_Transformers-BERT-yellow)

## ✨ Features

- **AI Mood Detection**: Uses a fine-tuned BERT model to analyze text and detect emotions (happy, sad, angry, energetic, calm)
- **Music Recommendations**: Fetches matching songs from Last.fm API based on detected mood
- **YouTube Music Integration**: Click any song to search it on YouTube Music
- **Beautiful UI**: Modern glassmorphism design with smooth Framer Motion animations

## 🏗️ Project Structure

```
mood-music-app/
├── backend/
│   ├── app.py              # Flask API server
│   └── model_files/        # BERT model weights (see setup)
│       ├── config.json
│       ├── model.safetensors  ← Download separately
│       ├── tokenizer_config.json
│       └── vocab.txt
├── frontend/
│   ├── src/
│   │   ├── App.jsx         # Main React component
│   │   ├── App.css         # Styles
│   │   └── main.jsx        # Entry point
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
└── README.md
```

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- Node.js 18+
- npm or yarn

### 1. Clone the repository

```bash
git clone https://github.com/Abhiman67/mood-music-app.git
cd mood-music-app
```

### 2. Download the Model File

The BERT model weights file is too large for GitHub. Download `model.safetensors` and place it in `backend/model_files/`:

**Option A**: Download from Hugging Face (recommended)
```bash
# Using huggingface-cli
pip install huggingface-hub
huggingface-cli download nateraw/bert-base-uncased-emotion model.safetensors --local-dir backend/model_files/
```

**Option B**: Use any BERT emotion model
You can use any compatible BERT emotion classifier. The model expects 5 classes: happy, sad, anger, energy, calm.

### 3. Set up the Backend

```bash
# Create virtual environment
python3 -m venv backend/.venv
source backend/.venv/bin/activate  # On Windows: backend\.venv\Scripts\activate

# Install dependencies
pip install flask flask-cors requests transformers torch

# Run the server
python backend/app.py
```

The backend will start at `http://127.0.0.1:5000`

### 4. Set up the Frontend

```bash
cd frontend
npm install
npm run dev
```

The frontend will start at `http://localhost:5173`

## 🎯 How It Works

1. **Enter your mood**: Type how you're feeling in the text box
2. **AI Analysis**: The BERT model classifies your text into one of 5 mood categories
3. **Song Matching**: Last.fm API returns top tracks matching your mood
4. **Listen**: Click any song card to search it on YouTube Music

## 🔧 API Endpoint

### POST `/recommend`

**Request:**
```json
{
  "text": "I'm feeling really happy today!"
}
```

**Response:**
```json
{
  "mood": "happy",
  "songs": [
    {
      "name": "Happy",
      "artist": "Pharrell Williams",
      "url": "https://last.fm/...",
      "image": "https://..."
    }
  ]
}
```

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| Frontend | React 19, Vite, Framer Motion, Tailwind CSS |
| Backend | Flask, Flask-CORS |
| AI Model | BERT (Hugging Face Transformers) |
| Music API | Last.fm |

## 📝 Environment Variables

The Last.fm API key is currently hardcoded in `backend/app.py`. For production, use environment variables:

```python
API_KEY = os.environ.get('LASTFM_API_KEY')
```

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

Made with ❤️ by [Abhiman67](https://github.com/Abhiman67)
