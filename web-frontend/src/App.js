import { useState } from "react";
import axios from "axios";
import UploadCSV from "./components/UploadCSV";
import Charts from "./components/Charts";
import Login from "./components/Login";

function App() {
  const [summary, setSummary] = useState(null);
  const [token, setToken] = useState(localStorage.getItem("token"));
  const [history, setHistory] = useState([]);

  const handleLogin = (newToken) => {
    setToken(newToken);
    localStorage.setItem("token", newToken);
  };

  const handleLogout = () => {
    setToken(null);
    localStorage.removeItem("token");
    setSummary(null);
    setHistory([]);
  };

  // --- NEW: Fetch History ---
  const fetchHistory = async () => {
    try {
      const res = await axios.get("http://127.0.0.1:8000/api/history/", {
        headers: { Authorization: `Bearer ${token}` },
      });
      setHistory(res.data);
    } catch (err) {
      alert("Could not fetch history");
    }
  };

  // --- NEW: Download PDF ---
  const downloadPDF = async () => {
    if (!summary?.id) return;
    try {
      const res = await axios.get(`http://127.0.0.1:8000/api/report/${summary.id}/`, {
        headers: { Authorization: `Bearer ${token}` },
        responseType: 'blob', // Important for PDF
      });
      // Create a link to download the blob
      const url = window.URL.createObjectURL(new Blob([res.data]));
      const link = document.createElement('a');
      link.href = url;
      link.setAttribute('download', `report_${summary.id}.pdf`);
      document.body.appendChild(link);
      link.click();
    } catch (err) {
      alert("Failed to download PDF");
    }
  };

  return (
    <div style={{ padding: "20px", fontFamily: "Arial" }}>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
        <h1>Chemical Equipment Visualizer</h1>
        {token && <button onClick={handleLogout} style={{ padding: "5px 10px" }}>Logout</button>}
      </div>

      {!token ? (
        <Login onLogin={handleLogin} />
      ) : (
        <div>
          {/* 1. Upload Section */}
          <UploadCSV onSuccess={setSummary} token={token} />

          {/* 2. Dashboard Section */}
          {summary && (
            <div style={{ marginBottom: "30px" }}>
              <h2>Analysis Results</h2>
              <p><strong>File ID:</strong> {summary.id} | <strong>Total Rows:</strong> {summary.total}</p>
              
              <button onClick={downloadPDF} style={{ background: "#4CAF50", color: "white", padding: "10px", border: "none", cursor: "pointer" }}>
                📥 Download PDF Report
              </button>

              <Charts summary={summary} />
            </div>
          )}

          <hr />

          {/* 3. History Section */}
          <button onClick={fetchHistory} style={{ marginTop: "20px", padding: "10px" }}>
            🔄 Refresh History
          </button>
          
          {history.length > 0 && (
            <div style={{ marginTop: "20px" }}>
              <h3>Last 5 Uploads</h3>
              <ul>
                {history.map((item) => (
                  <li key={item.id}>
                    <strong>{item.filename}</strong> (ID: {item.id}) - {new Date(item.uploaded_at).toLocaleString()}
                  </li>
                ))}
              </ul>
            </div>
          )}
        </div>
      )}
    </div>
  );
}

export default App;