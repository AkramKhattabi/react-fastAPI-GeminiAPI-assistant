import { useState } from "react";
import "./App.css";

function App() {
  const [question, setQuestion] = useState("");
  const [result, setResult] = useState(null);
  const [history, setHistory] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function handleAsk() {
    setLoading(true);
    setError("");
    setResult(null);

    try {
      const response = await fetch("http://127.0.0.1:8000/ask", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({ question })
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || "Erreur backend");
      }

      const data = await response.json();

      setResult(data);
      setHistory((currentHistory) => [data, ...currentHistory]);
      setQuestion("");
    } catch (err) {
      setError(err.message || "Impossible de contacter le backend.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="page">
      <section className="card">
        <p className="eyebrow">mini app full-stack IA</p>
        <h1>Mini Assistant IA</h1>
        <p className="subtitle">
          Pose une question ou colle un texte. Le backend analyse le contenu
          et retourne une réponse structurée comme une feature IA MVP.
        </p>

        <textarea
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          placeholder="Exemple : J’ai un bug urgent en production sur mon dashboard client..."
        />

        <button onClick={handleAsk} disabled={loading || !question.trim()}>
          {loading ? "Analyse en cours..." : "Analyser"}
        </button>

        {error && <div className="error">{error}</div>}

        {result && (
          <div className="answer">
            <div className="answer-header">
              <h2>Analyse IA</h2>
              <span className={`priority ${result.priority}`}>
                {result.priority}
              </span>
            </div>

            <div className="result-block">
              <h3>Résumé</h3>
              <p>{result.summary}</p>
            </div>

            <div className="result-block">
              <h3>Mots-clés</h3>
              <div className="keywords">
                {result.keywords.map((keyword, index) => (
                  <span key={index}>{keyword}</span>
                ))}
              </div>
            </div>

            <div className="result-block">
              <h3>Recommandation</h3>
              <p>{result.recommendation}</p>
            </div>
          </div>
        )}

        {history.length > 0 && (
          <div className="history">
            <h2>Historique</h2>

            {history.map((item, index) => (
              <article className="history-item" key={index}>
                <div className="history-top">
                  <strong>{item.question}</strong>
                  <span className={`priority ${item.priority}`}>
                    {item.priority}
                  </span>
                </div>
                <p>{item.recommendation}</p>
              </article>
            ))}
          </div>
        )}
      </section>
    </main>
  );
}

export default App;