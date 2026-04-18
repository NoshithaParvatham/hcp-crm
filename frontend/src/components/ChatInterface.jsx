import React, { useState } from "react";
import axios from "axios";

function ChatInterface({ onFillForm }) {
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);

  const handleGenerate = async () => {
    if (!input.trim()) return;

    try {
      setLoading(true);

      const res = await axios.post("http://127.0.0.1:8000/ai-log", {
        message: input
      });

      onFillForm(res.data);
    } catch (err) {
      console.error(err);
      alert("Error connecting to backend");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <h2 style={{ marginBottom: "15px" }}>AI Assistant</h2>

      <textarea
        style={{
          width: "100%",
          height: "120px",
          padding: "10px",
          borderRadius: "6px",
          border: "1px solid #ccc"
        }}
        placeholder="Describe interaction..."
        value={input}
        onChange={(e) => setInput(e.target.value)}
      />

      <br /><br />

      <button
        onClick={handleGenerate}
        style={{
          width: "100%",
          padding: "12px",
          backgroundColor: "#007bff",
          color: "white",
          border: "none",
          borderRadius: "6px",
          fontWeight: "bold",
          cursor: "pointer"
        }}
      >
        {loading ? "Generating..." : "Generate AI Data"}
      </button>
    </div>
  );
}

export default ChatInterface;