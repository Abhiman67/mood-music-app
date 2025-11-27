import { useState } from 'react';
import axios from 'axios';
import { motion } from 'framer-motion';
import { Music, Disc, Loader2 } from 'lucide-react';
import './App.css'; // This connects the standard CSS file

function App() {
  const [input, setInput] = useState("");
  const [mood, setMood] = useState("");
  const [songs, setSongs] = useState([]);
  const [loading, setLoading] = useState(false);

  const getRecommendations = async () => {
    if (!input) return;
    setLoading(true);
    setSongs([]);
    setMood("");
    
    try {
      const res = await axios.post('http://127.0.0.1:5000/recommend', { text: input });
      setMood(res.data.mood);
      setSongs(res.data.songs);
    } catch (error) {
      console.error(error);
    }
    setLoading(false);
  };

  return (
    <div className="app-container">
      {/* Background Blobs */}
      <div className="blob purple"></div>
      <div className="blob blue"></div>

      <div className="content">
        <motion.h1 
          initial={{ y: -50, opacity: 0 }} 
          animate={{ y: 0, opacity: 1 }}
          className="title"
        >
          VIBE CHECK
        </motion.h1>
        <p className="subtitle">AI-Powered Music Curator</p>

        <div className="search-box">
          <input 
            type="text" 
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder="How are you feeling right now?"
            onKeyDown={(e) => e.key === 'Enter' && getRecommendations()}
          />
          <button onClick={getRecommendations}>
            {loading ? <Loader2 className="spinner" /> : "GO"}
          </button>
        </div>

        {mood && (
          <motion.div 
            initial={{ scale: 0.8, opacity: 0 }}
            animate={{ scale: 1, opacity: 1 }}
            className="mood-display"
          >
            <span className="mood-label">Detected Mood: </span>
            <span className="mood-value">{mood}</span>
          </motion.div>
        )}

        <div className="song-grid">
          {songs.map((song, index) => (
            <motion.a 
              /* --- CHANGE: Replaced Last.fm URL with YouTube Search --- */
              href={`https://music.youtube.com/search?q=${encodeURIComponent(song.name + " " + song.artist)}`}
              target="_blank"
              key={index}
              initial={{ y: 50, opacity: 0 }}
              animate={{ y: 0, opacity: 1 }}
              transition={{ delay: index * 0.1 }}
              className="song-card"
            >
              <img src={song.image} alt={song.name} />
              <div className="song-info">
                <h3>{song.name}</h3>
                <p>{song.artist}</p>
              </div>
              <Disc className="disc-icon" />
            </motion.a>
          ))}
        </div>
      </div>
    </div>
  );
}

export default App;