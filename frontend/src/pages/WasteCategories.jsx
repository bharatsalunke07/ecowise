
import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import API from "../services/api";
import {
  Recycle,
  ArrowLeft,
  Leaf,
  LoaderCircle,
} from "lucide-react";

import "./WasteCategories.css";

function WasteCategories() {
  const [categories, setCategories] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    const fetchCategories = async () => {
      try {
        const response = await API.get("waste/categories/");
        setCategories(response.data);
      } catch (err) {
        console.error("Failed to fetch categories:", err);
        setError("Unable to load waste categories. Please try again.");
      } finally {
        setLoading(false);
      }
    };

    fetchCategories();
  }, []);

  return (
    <div className="waste-categories-page">
      <header className="waste-categories-header">
        <Link to="/dashboard" className="back-dashboard">
          <ArrowLeft size={18} />
          Back to Dashboard
        </Link>

        <Link to="/" className="waste-brand">
          <Recycle size={25} />
          EcoWise
        </Link>
      </header>

      <main className="waste-categories-main">
        <div className="waste-categories-heading">
          <span>
            <Leaf size={16} />
            SMART WASTE MANAGEMENT
          </span>

          <h1>Explore Waste Categories</h1>

          <p>
            Discover different types of household waste and
            learn how to manage them responsibly.
          </p>
        </div>

        {loading && (
          <div className="categories-loading">
            <LoaderCircle className="loading-icon" />
            <p>Loading waste categories...</p>
          </div>
        )}

        {error && (
          <div className="categories-error">
            {error}
          </div>
        )}

        {!loading && !error && (
          <div className="waste-categories-grid">
            {categories.map((category) => (
              <article
                className="waste-category-card"
                key={category.id}
              >
                <div className="category-card-icon">
                  <Recycle size={28} />
                </div>

                <h2>{category.name}</h2>

                <p>{category.description}</p>

                <div className="category-card-info">
                  <h3>Examples</h3>
                  <p>{category.examples || "Not available"}</p>
                </div>

                <div className="category-card-info">
                  <h3>Disposal Guidance</h3>
                  <p>
                    {category.disposal_guidance || "Not available"}
                  </p>
                </div>
              </article>
            ))}
          </div>
        )}
      </main>
    </div>
  );
}

export default WasteCategories;
