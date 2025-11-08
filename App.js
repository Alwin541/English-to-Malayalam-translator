import React, { useState } from "react";
import "./App.css";

function App() {
  const [inputText, setInputText] = useState("");
  const [outputText, setOutputText] = useState("");
  const [language, setLanguage] = useState("English → Malayalam");

  const handleTranslate = async () => {
    const response = await fetch("http://127.0.0.1:8000/translate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        text: inputText,
        direction: language === "English → Malayalam" ? "en-ml" : "ml-en",
      }),
    });
    const data = await response.json();
    setOutputText(data.translation);
  };

  return (
    <div className="App">
      <div className="container">
        <h1>🌍 AI Translator</h1>

        <select
          value={language}
          onChange={(e) => setLanguage(e.target.value)}
          className="dropdown"
        >
          <option>English → Malayalam</option>
          <option>Malayalam → English</option>
        </select>

        <textarea
          placeholder="Type text here..."
          value={inputText}
          onChange={(e) => setInputText(e.target.value)}
          className="input-box"
        ></textarea>

        <button onClick={handleTranslate} className="translate-btn">
          Translate →
        </button>

        <h3>Translated Text:</h3>
        <textarea
          value={outputText}
          readOnly
          className="output-box"
        ></textarea>
      </div>
    </div>
  );
}

export default App;
