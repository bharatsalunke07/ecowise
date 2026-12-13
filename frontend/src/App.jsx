
import {
  ArrowRight,
  Recycle,
  Leaf,
  ScanSearch,
  Lightbulb,
  ShieldCheck,
  Camera,
  Sparkles,
  Menu,
  X,
  Trash2,
  Heart,
  Sprout,
  Globe2,
} from "lucide-react";
import { useState } from "react";
import "./App.css";
import { BrowserRouter, Routes, Route } from "react-router-dom";
import Login from "./pages/Login";
import Dashboard from "./pages/Dashboard";
import WasteCategories from "./pages/WasteCategories";
import WasteDetection from "./pages/WasteDetection";

import ProtectedRoute from "./components/ProtectedRoute";
import DetectionHistory from "./pages/DetectionHistory";

const categories = [
  { name: "Plastic", icon: "♻️", description: "Bottles, containers and packaging", color: "green" },
  { name: "Paper", icon: "📄", description: "Newspapers, cardboard and paper", color: "yellow" },
  { name: "Glass", icon: "🫙", description: "Bottles, jars and glass items", color: "blue" },
  { name: "Metal", icon: "🥫", description: "Cans, tins and metal objects", color: "orange" },
  { name: "Organic", icon: "🍂", description: "Food scraps and garden waste", color: "lime" },
  { name: "E-Waste", icon: "🔋", description: "Batteries and electronic items", color: "purple" },
];

const features = [
  {
    icon: ScanSearch,
    title: "AI Waste Detection",
    description: "Identify household waste materials using image recognition technology.",
  },
  {
    icon: Lightbulb,
    title: "Smart Reuse Ideas",
    description: "Discover creative and practical ways to give everyday waste a second life.",
  },
  {
    icon: ShieldCheck,
    title: "Responsible Disposal",
    description: "Learn how to recycle and dispose of materials responsibly.",
  },
];

function HomePage()  {
  const [menuOpen, setMenuOpen] = useState(false);

  const closeMenu = () => setMenuOpen(false);

  return (
    <div className="app">
      <header className="navbar">
        <a href="#home" className="brand" onClick={closeMenu}>
          <span className="brand-icon"><Recycle size={25} /></span>
          <span>Eco<span>Wise</span></span>
        </a>

        <button
          className="menu-toggle"
          onClick={() => setMenuOpen(!menuOpen)}
          aria-label="Toggle navigation"
        >
          {menuOpen ? <X /> : <Menu />}
        </button>

        <nav className={menuOpen ? "nav-links open" : "nav-links"}>
          <a href="#home" onClick={closeMenu}>Home</a>
          <a href="#categories" onClick={closeMenu}>Waste Categories</a>
          <a href="#how-it-works" onClick={closeMenu}>How It Works</a>
          <a href="#features" onClick={closeMenu}>Features</a>
          <a href="#about" onClick={closeMenu}>About</a>
        </nav>

        <a href="/login" className="nav-button">
          Get Started <ArrowRight size={17} />
        </a>
      </header>

      <main>
        <section className="hero" id="home">
          <div className="hero-content">
            <div className="eyebrow">
              <Sparkles size={15} />
              SMARTER WASTE. GREENER FUTURE.
            </div>

            <h1>
              Don't Waste It.
              <br />
              <span>Reimagine It.</span>
            </h1>

            <p className="hero-description">
              Turn everyday household waste into something useful.
              EcoWise uses AI to identify waste and suggest creative
              reuse ideas for a cleaner, greener tomorrow.
            </p>

            <div className="hero-actions">
              <a href="#get-started" className="primary-button">
                Explore EcoWise <ArrowRight size={18} />
              </a>
              <a href="#how-it-works" className="secondary-button">
                Discover How It Works
              </a>
            </div>

            <div className="hero-trust">
              <span><Leaf size={17} /> Reduce waste</span>
              <span><Heart size={17} /> Reuse creatively</span>
              <span><Globe2 size={17} /> Protect our planet</span>
            </div>
          </div>

          <div className="hero-visual">
            <div className="visual-circle circle-one"></div>
            <div className="visual-circle circle-two"></div>

            <div className="hero-art">
              <div className="art-leaf leaf-one">🌿</div>
              <div className="art-leaf leaf-two">🍃</div>
              <div className="plant-pot">
                <div className="plant">🌱</div>
                <div className="pot"></div>
              </div>
              <div className="floating-card card-ai">
                <span className="floating-icon"><ScanSearch size={19} /></span>
                <div>
                  <strong>AI Detection</strong>
                  <small>Identify your waste</small>
                </div>
              </div>
              <div className="floating-card card-reuse">
                <span className="floating-icon"><Lightbulb size={19} /></span>
                <div>
                  <strong>Reuse Ideas</strong>
                  <small>Give waste a new life</small>
                </div>
              </div>
              <div className="art-caption">A little change. A greener world.</div>
            </div>
          </div>
        </section>

        <section className="impact-strip">
          <div>
            <strong>01</strong>
            <span>Upload household waste</span>
          </div>
          <div>
            <strong>02</strong>
            <span>Let AI identify it</span>
          </div>
          <div>
            <strong>03</strong>
            <span>Discover reuse possibilities</span>
          </div>
        </section>

        <section className="section categories-section" id="categories">
          <div className="section-heading">
            <span className="section-label">EXPLORE MATERIALS</span>
            <h2>Every material has <span>a second chance.</span></h2>
            <p>
              Different types of waste have different possibilities.
              Explore the categories EcoWise is designed to recognize.
            </p>
          </div>

          <div className="category-grid">
            {categories.map((category) => (
              <article className="category-card" key={category.name}>
                <div className={`category-icon ${category.color}`}>
                  {category.icon}
                </div>
                <h3>{category.name}</h3>
                <p>{category.description}</p>
                <span className="category-arrow"><ArrowRight size={18} /></span>
              </article>
            ))}
          </div>
        </section>

        <section className="how-section" id="how-it-works">
          <div className="section-heading">
            <span className="section-label">SIMPLE PROCESS</span>
            <h2>From waste to <span>wonder.</span></h2>
            <p>Three simple steps to discover the hidden potential in your waste.</p>
          </div>

          <div className="steps-grid">
            <article className="step-card">
              <div className="step-number">01</div>
              <div className="step-icon"><Camera size={27} /></div>
              <h3>Upload an Image</h3>
              <p>Take a picture or upload an image of your household waste.</p>
            </article>

            <article className="step-card">
              <div className="step-number">02</div>
              <div className="step-icon"><ScanSearch size={27} /></div>
              <h3>AI Identifies Waste</h3>
              <p>Our AI-powered system analyzes the image and predicts its category.</p>
            </article>

            <article className="step-card">
              <div className="step-number">03</div>
              <div className="step-icon"><Sprout size={27} /></div>
              <h3>Discover Reuse Ideas</h3>
              <p>Get useful reuse suggestions, recycling tips and disposal guidance.</p>
            </article>
          </div>
        </section>

        <section className="section features-section" id="features">
          <div className="features-intro">
            <span className="section-label">WHY ECOWISE?</span>
            <h2>Technology with a <span>purpose.</span></h2>
            <p>
              Combining artificial intelligence with environmental awareness
              to make responsible waste management easier for everyone.
            </p>
            <a href="#get-started" className="text-link">
              Discover EcoWise <ArrowRight size={18} />
            </a>
          </div>

          <div className="feature-list">
            {features.map((feature) => {
              const Icon = feature.icon;
              return (
                <article className="feature-item" key={feature.title}>
                  <div className="feature-icon"><Icon size={25} /></div>
                  <div>
                    <h3>{feature.title}</h3>
                    <p>{feature.description}</p>
                  </div>
                </article>
              );
            })}
          </div>
        </section>

        <section className="cta-section" id="get-started">
          <div className="cta-decoration">🌍</div>
          <span className="section-label">YOUR ACTION MATTERS</span>
          <h2>Make waste useful.<br /><span>Make the future sustainable.</span></h2>
          <p>Small actions today can create a cleaner world tomorrow.</p>
          <a href="#home" className="cta-button">
            Start Exploring <ArrowRight size={18} />
          </a>
        </section>
      </main>

      <footer className="footer" id="about">
        <a href="#home" className="brand footer-brand">
          <span className="brand-icon"><Recycle size={23} /></span>
          <span>Eco<span>Wise</span></span>
        </a>
        <p>Turning waste into possibilities. Building a greener tomorrow.</p>
        <span className="copyright">© {new Date().getFullYear()} EcoWise. All rights reserved.</span>
      </footer>
    </div>
  );
}


function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<HomePage />} />
        <Route path="/login" element={<Login />} />
        <Route
  path="/dashboard"
  element={
    <ProtectedRoute>
      <Dashboard />
    </ProtectedRoute>
  }
/>
<Route
  path="/waste-categories"
  element={
    <ProtectedRoute>
      <WasteCategories />
    </ProtectedRoute>
  }
/>
<Route
  path="/waste-detection"
  element={
    <ProtectedRoute>
      <WasteDetection />
    </ProtectedRoute>
  }
/>
<Route
  path="/detection-history"
  element={
    <ProtectedRoute>
      <DetectionHistory />
    </ProtectedRoute>
  }
/>
      </Routes>
    </BrowserRouter>
  );
}

export default App;
