
import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import {
  ArrowLeft,
  History,
  Image,
  LoaderCircle,
  RefreshCw,
  Trash2
} from "lucide-react";
import API from "../services/api";
import "./DetectionHistory.css";

function DetectionHistory() {
  const [history, setHistory] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

 
const fetchHistory = async () => {
  setLoading(true);
  setError("");

const deleteHistory = async (id) => {
  const confirmed = window.confirm(
    "Are you sure you want to delete this detection record?"
  );

  if (!confirmed) return;

  try {
    await API.delete(`detection/history/${id}/`);

    setHistory((previousHistory) =>
      previousHistory.filter((item) => item.id !== id)
    );
  } catch (err) {
    alert(
      err.response?.data?.detail ||
      "Unable to delete this record."
    );
  }
};

  try {
    const response = await API.get("detection/history/");
    setHistory(response.data);
  } catch (err) {
    setError(
      err.response?.data?.detail ||
      "Unable to load detection history."
    );
  } finally {
    setLoading(false);
  }
};

useEffect(() => {
  fetchHistory();
}, []);


  return (
    <div className="history-page">
      <header className="history-header">
        <Link to="/dashboard" className="history-back">
          <ArrowLeft size={18} /> Dashboard
        </Link>

        <h1><History size={25} /> Detection History</h1>
        <p>View your previously analyzed household waste images.</p>
        <button
  className="history-refresh"
  onClick={fetchHistory}
  disabled={loading}
>
  <RefreshCw
    size={17}
    className={loading ? "history-spinner" : ""}
  />
  {loading ? "Refreshing..." : "Refresh History"}
</button>
      </header>

      <main className="history-container">
        {loading ? (
          <div className="history-message">
            <LoaderCircle className="history-spinner" />
            Loading detection history...
          </div>
        ) : error ? (
          <div className="history-message history-error">
            {error}
          </div>
        ) : history.length === 0 ? (
          <div className="history-empty">
            <Image size={45} />
            <h2>No detection history yet</h2>
            <p>Upload your first waste image to see it here.</p>
            <Link to="/waste-detection" className="history-action">
              Start Detection
            </Link>
          </div>
        ) : (
          <>
            <div className="history-summary">
              <h2>Your Previous Uploads</h2>
              <span>{history.length} Records</span>
            </div>

            <div className="history-grid">
              {history.map((item) => (
                <article className="history-card" key={item.id}>
                  <img
                    src={item.image}
                    alt="Uploaded waste"
                    className="history-image"
                  />

                  <div className="history-card-content">
                    <span className="history-status">
                      {item.detected ? "Detection Complete" : "No Object Detected"}
                    </span>

                    <h3>
                      {item.detected ? item.category : "Not Detected"}
                    </h3>

                    {item.confidence !== null && (
                      <p>
                        Confidence: {Number(item.confidence).toFixed(2)}%
                      </p>
                    )}

                    <p className="history-date">
                      {new Date(item.uploaded_at).toLocaleString()}
                    </p>

                    {item.detections?.length > 0 && (
                      <div className="history-detections">
                        {item.detections.length} object(s) detected
                      </div>
                      
                    )}
                    <button
  className="history-delete"
  onClick={() => deleteHistory(item.id)}
>
  <Trash2 size={16} />
  Delete Record
</button>
                  </div>
                </article>
              ))}
            </div>
          </>
        )}
      </main>
    </div>
  );
}

export default DetectionHistory;
