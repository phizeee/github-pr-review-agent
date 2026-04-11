import React, { useState } from "react";

type AgentStep = {
  name: string;
  status: string;
};

type ReviewResponse = {
  summary: string;
  risk_level: string;
  risks: string[];
  test_suggestions: string[];
  files_changed: string[];
  agent_steps: AgentStep[];
  review_source: string;
};

function App() {
  const [diffText, setDiffText] = useState("");
  const [result, setResult] = useState<ReviewResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleReview = async () => {
    setLoading(true);
    setResult(null);
    setError("");

    try {
      const response = await fetch("https://github-pr-review-agent-h5zw.onrender.com/review/", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          diff_text: diffText,
        }),
      });

      if (!response.ok) {
        throw new Error("Backend request failed");
      }

      const data = await response.json();
      setResult(data);
    } catch (err) {
      console.error(err);
      setError("Request failed. Make sure backend is running.");
    } finally {
      setLoading(false);
    }
  };

  const loadSample = () => {
    setDiffText(`diff --git a/login.py b/login.py
+ password = "123456"
+ print("debugging")`);
  };

  const clearAll = () => {
    setDiffText("");
    setResult(null);
    setError("");
  };

  const copyDiff = async () => {
    try {
      await navigator.clipboard.writeText(diffText);
      alert("Diff copied");
    } catch (error) {
      console.error("Copy failed", error);
      alert("Copy failed");
    }
  };

  const copyResult = async () => {
  if (!result) return;

  try {
    await navigator.clipboard.writeText(JSON.stringify(result, null, 2));
    alert("Result copied");
  } catch (error) {
    console.error("Copy failed", error);
    alert("Copy failed");
  }
};

  const sectionStyle: React.CSSProperties = {
    background: "#ffffff",
    border: "1px solid #e5e7eb",
    borderRadius: "12px",
    padding: "20px",
    marginTop: "20px",
    boxShadow: "0 2px 8px rgba(0,0,0,0.05)",
  };

  return (
    <div style={{ minHeight: "100vh", background: "#f9fafb", padding: "40px 20px" }}>
      <div style={{ maxWidth: "900px", margin: "0 auto" }}>
        <h1>GitHub PR Review Agent</h1>

        <textarea
          rows={10}
          style={{ width: "100%", marginBottom: "10px" }}
          value={diffText}
          onChange={(e) => setDiffText(e.target.value)}
        />

        <div>
          <button onClick={handleReview} disabled={loading}>
            {loading ? "Analyzing..." : "Review PR"}
          </button>

          <button onClick={loadSample} style={{ marginLeft: "10px" }}>
            Try Sample
          </button>

          <button onClick={clearAll} style={{ marginLeft: "10px" }}>
            Clear
          </button>

          <button onClick={copyDiff} style={{ marginLeft: "10px" }}>
            Copy Diff
          </button>
        </div>

        {error && <p style={{ color: "red" }}>{error}</p>}

        {result && (
          <>
            <h2 style={{ marginTop: "30px" }}>Review Result</h2>
            <button onClick={copyResult} style={{ marginBottom: "10px" }}>
              Copy Result
            </button>

            <div style={sectionStyle}>
              <h3>Summary</h3>
              <p>{result.summary}</p>

              <p style={{ fontSize: "14px", color: "#6b7280" }}>
                Source: {result.review_source}
              </p>

              <h3>Risk Level: {result.risk_level}</h3>

              <h3>Risks</h3>
              <ul>
                {result.risks.map((r, i) => (
                  <li key={i}>{r}</li>
                ))}
              </ul>

              <h3>Test Suggestions</h3>
              <ul>
                {result.test_suggestions.map((t, i) => (
                  <li key={i}>{t}</li>
                ))}
              </ul>

              <h3>Files Changed</h3>
              <ul>
                {result.files_changed.map((f, i) => (
                  <li key={i}>{f}</li>
                ))}
              </ul>

              <h3>Agent Steps</h3>
              <ul>
                {result.agent_steps.map((s, i) => (
                  <li key={i}>
                    {s.name} - {s.status}
                  </li>
                ))}
              </ul>
            </div>
          </>
        )}
      </div>
    </div>
  );
}

export default App;