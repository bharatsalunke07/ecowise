
import { useRef, useState } from "react";
import { useNavigate } from "react-router-dom";
import {
  ArrowLeft,
  Upload,
  Image,
  X,
  Recycle,
  Sparkles,
  Leaf,
  RefreshCw,
  Trash2
} from "lucide-react";

import "./WasteDetection.css";
import API from "../services/api";

function WasteDetection() {
  const navigate = useNavigate();
  const fileInputRef = useRef(null);

  const [selectedFile, setSelectedFile] = useState(null);
  const [preview, setPreview] = useState("");
  const [error, setError] = useState("");
  const [uploading, setUploading] = useState(false);
  const [uploadSuccess, setUploadSuccess] = useState("");
  const [prediction, setPrediction] = useState(null);

  // Recommendation states
  const [recommendations, setRecommendations] = useState(null);
  const [recommendationLoading, setRecommendationLoading] = useState(false);
  const [recommendationError, setRecommendationError] = useState("");

  const handleFileChange = (event) => {
    const file = event.target.files?.[0];

    if (!file) return;

    setError("");
    setUploadSuccess("");
    setPrediction(null);
    setRecommendations(null);
    setRecommendationError("");

    const allowedTypes = [
      "image/jpeg",
      "image/png",
      "image/webp"
    ];

    if (!allowedTypes.includes(file.type)) {
      setError("Please select a JPG, PNG, or WEBP image.");
      return;
    }

    if (file.size > 5 * 1024 * 1024) {
      setError("Image size must be less than 5 MB.");
      return;
    }

    if (preview) {
      URL.revokeObjectURL(preview);
    }

    setSelectedFile(file);
    setPreview(URL.createObjectURL(file));
  };

  const removeImage = () => {
    if (preview) {
      URL.revokeObjectURL(preview);
    }

    setSelectedFile(null);
    setPreview("");
    setError("");
    setUploadSuccess("");
    setPrediction(null);
    setRecommendations(null);
    setRecommendationError("");

    if (fileInputRef.current) {
      fileInputRef.current.value = "";
    }
  };

  const handleUploadClick = () => {
    fileInputRef.current?.click();
  };

  const handleAnalyze = async () => {
    if (!selectedFile) return;

    setUploading(true);
    setError("");
    setUploadSuccess("");
    setPrediction(null);
    setRecommendations(null);
    setRecommendationError("");

    try {
      const formData = new FormData();
      formData.append("image", selectedFile);

      // Step 1: Upload image and get AI prediction
      const response = await API.post(
        "detection/upload/",
        formData,
        {
          headers: {
            "Content-Type": "multipart/form-data"
          }
        }
      );

      console.log("AI Detection Response:", response.data);

      const predictionResult = response.data.prediction;

      setPrediction(predictionResult);
      setUploadSuccess("Image analyzed successfully!");

      // Step 2: Get recommendations for detected category
      if (predictionResult?.detected && predictionResult?.category) {
        setRecommendationLoading(true);

        try {
          const recommendationResponse = await API.get(
            "recommendations/",
            {
              params: {
                category: predictionResult.category
              }
            }
          );

          console.log(
            "Waste Recommendations:",
            recommendationResponse.data
          );

          setRecommendations(
            recommendationResponse.data.recommendations
          );

        } catch (recommendationErr) {
          console.error(
            "Recommendation error:",
            recommendationErr
          );

          setRecommendationError(
            "Unable to load recommendations. Please try again."
          );

        } finally {
          setRecommendationLoading(false);
        }
      }

    } catch (err) {
      console.error("AI detection error:", err);

      const errorMessage = err.response?.data?.detail;

      setError(
        typeof errorMessage === "string"
          ? errorMessage
          : "Image analysis failed. Please try again."
      );

    } finally {
      setUploading(false);
    }
  };

  return (
    <div className="detection-page">

      <header className="detection-header">

        <button
          className="back-button"
          onClick={() => navigate("/dashboard")}
        >
          <ArrowLeft size={18} />
          Back to Dashboard
        </button>

        <div className="detection-brand">
          <Recycle size={25} />
          <span>EcoWise</span>
        </div>

      </header>

      <main className="detection-container">

        <div className="detection-heading">

          <span className="detection-tag">
            AI WASTE ANALYSIS
          </span>

          <h1>Identify Your Waste</h1>

          <p>
            Upload a picture of your household waste to identify
            its category using our trained AI model and receive
            useful waste management recommendations.
          </p>

        </div>

        <section className="upload-card">

          <div className="upload-icon">
            <Upload size={30} />
          </div>

          <h2>Upload Waste Image</h2>

          <p>
            Choose a clear image of the waste item you want to identify.
          </p>

          <input
            ref={fileInputRef}
            type="file"
            accept="image/jpeg,image/png,image/webp"
            onChange={handleFileChange}
            hidden
          />

          {!preview ? (

            <button
              type="button"
              className="choose-image-button"
              onClick={handleUploadClick}
            >
              <Image size={19} />
              Choose Image
            </button>

          ) : (

            <div className="image-preview-container">

              <img
                src={preview}
                alt="Selected waste"
                className="waste-image-preview"
              />

              <button
                type="button"
                className="remove-image-button"
                onClick={removeImage}
                aria-label="Remove selected image"
              >
                <X size={18} />
              </button>

              <p className="selected-file-name">
                {selectedFile?.name}
              </p>

            </div>

          )}

          <p className="upload-formats">
            Supported formats: JPG, PNG, WEBP · Maximum size: 5 MB
          </p>

          {error && (
            <p className="upload-error">{error}</p>
          )}

          <button
            type="button"
            className="analyze-button"
            disabled={!selectedFile || uploading}
            onClick={handleAnalyze}
          >
            {uploading ? "Analyzing Image..." : "Analyze Waste"}
          </button>

          {uploadSuccess && (
            <p className="upload-success">
              {uploadSuccess}
            </p>
          )}

        </section>

        {/* AI Prediction Results */}

        {prediction && (

          <section className="prediction-card">

            <div className="prediction-heading">
              <Sparkles size={23} />
              <h2>AI Detection Results</h2>
            </div>

            {prediction.detected ? (

              <>

                <div className="prediction-main">

                  <span className="prediction-label">
                    Detected Waste Category
                  </span>

                  <h3>{prediction.category}</h3>

                  <p>
                    Confidence: {prediction.confidence}%
                  </p>
                  {prediction.confidence < 40 && (
  <div className="low-confidence-warning">
    <strong>⚠ Low Confidence Prediction</strong>
    <p>
      The AI is not sufficiently confident about this result.
      Please verify the waste category before following
      these recommendations.
    </p>
  </div>
)}

                </div>

                {prediction.detections?.length > 0 && (

                  <div className="detection-list">

                    <h3>All Detected Objects</h3>

                    {prediction.detections.map((item, index) => (

                      <div
                        className="detection-item"
                        key={`${item.category}-${index}`}
                      >

                        <span>{item.category}</span>

                        <strong>
                          {item.confidence}%
                        </strong>

                      </div>

                    ))}

                  </div>

                )}

              </>

            ) : (

              <div className="no-detection-message">
                <h3>No Waste Object Detected</h3>

                <p>
                  The AI model could not identify a waste object
                  in this image. Try uploading a clearer image
                  with the waste item visible.
                </p>
              </div>

            )}

          </section>

        )}

        {/* Waste Recommendations */}

        {prediction?.detected && (

          <section className="recommendation-card">

            <div className="recommendation-heading">
              <Leaf size={24} />
              <div>
                <h2>Waste Management Recommendations</h2>
                <p>
                  Suggestions for your detected {prediction.category} waste.
                </p>
              </div>
            </div>

            {recommendationLoading && (
              <p className="recommendation-status">
                Loading recommendations...
              </p>
            )}

            {recommendationError && (
              <p className="recommendation-error">
                {recommendationError}
              </p>
            )}

            {recommendations && (

              <div className="recommendation-sections">

                <div className="recommendation-section">
                  <div className="recommendation-section-title">
                    <RefreshCw size={20} />
                    <h3>Reuse Ideas</h3>
                  </div>

                  <ul>
                    {recommendations.reuse?.map((item, index) => (
                      <li key={index}>{item}</li>
                    ))}
                  </ul>
                </div>

                <div className="recommendation-section">
                  <div className="recommendation-section-title">
                    <Recycle size={20} />
                    <h3>Recycling Suggestions</h3>
                  </div>

                  <ul>
                    {recommendations.recycling?.map((item, index) => (
                      <li key={index}>{item}</li>
                    ))}
                  </ul>
                </div>

                <div className="recommendation-section">
                  <div className="recommendation-section-title">
                    <Trash2 size={20} />
                    <h3>Safe Disposal</h3>
                  </div>

                  <ul>
                    {recommendations.disposal?.map((item, index) => (
                      <li key={index}>{item}</li>
                    ))}
                  </ul>
                </div>

              </div>

            )}

          </section>

        )}

        <p className="detection-note">
          <strong>Note:</strong> AI predictions are based on the
          trained YOLO model. Results may vary depending on image
          quality and the objects visible. Recommendations are
          general guidance; follow local waste disposal rules.
        </p>

      </main>

    </div>
  );
}

export default WasteDetection;
