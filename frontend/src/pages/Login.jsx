
import { useState } from "react";
import {
  Recycle,
  Mail,
  LockKeyhole,
  UserRound,
  Eye,
  EyeOff,
  ArrowRight,
  Leaf,
  ShieldCheck,
} from "lucide-react";
import { Link, useNavigate } from "react-router-dom";
import API from "../services/api";
import "./Login.css";

function Login() {
    const navigate = useNavigate();
  const [isRegister, setIsRegister] = useState(false);
  const [showPassword, setShowPassword] = useState(false);
  const [showConfirmPassword, setShowConfirmPassword] = useState(false);
  const [isLoading, setIsLoading] = useState(false);

  const [formData, setFormData] = useState({
    fullName: "",
    email: "",
    password: "",
    confirmPassword: "",
  });

  const [message, setMessage] = useState("");
  const [messageType, setMessageType] = useState("");

  const handleChange = (event) => {
    setFormData({
      ...formData,
      [event.target.name]: event.target.value,
    });
    setMessage("");
  };

  const handleSubmit = async (event) => {
    event.preventDefault();
    setMessage("");
    setMessageType("");

    const email = formData.email.trim().toLowerCase();
    const password = formData.password;

    if (!email || !password) {
      setMessage("Please enter your email and password.");
      setMessageType("error");
      return;
    }

    if (isRegister) {
      if (!formData.fullName.trim()) {
        setMessage("Please enter your full name.");
        setMessageType("error");
        return;
      }

      if (password.length < 8) {
        setMessage("Password must contain at least 8 characters.");
        setMessageType("error");
        return;
      }

      if (password !== formData.confirmPassword) {
        setMessage("Passwords do not match.");
        setMessageType("error");
        return;
      }
    }

    setIsLoading(true);

    try {
      if (isRegister) {
        const response = await API.post("accounts/register/", {
  username: email,
  email: email,
  full_name: formData.fullName.trim(),
  password: password,
  password2: formData.confirmPassword,
});

        setMessage(
          response.data.message || "Registration successful. Please sign in."
        );
        setMessageType("success");

        setFormData({
          fullName: "",
          email: email,
          password: "",
          confirmPassword: "",
        });

        setIsRegister(false);
      } else {
        const response = await API.post("accounts/login/", {
          username: email,
          password: password,
        });

        localStorage.setItem("accessToken", response.data.access);
        localStorage.setItem("refreshToken", response.data.refresh);
        navigate("/dashboard");

        setMessage("Login successful!");
        setMessageType("success");

        
      }
    } catch (error) {
      const data = error.response?.data;

      if (data) {
        const errorMessage = Object.entries(data)
          .map(([field, value]) => {
            const details = Array.isArray(value)
              ? value.join(" ")
              : typeof value === "string"
                ? value
                : JSON.stringify(value);

            return `${field}: ${details}`;
          })
          .join(" ");

        setMessage(errorMessage || "Request failed. Please try again.");
      } else {
        setMessage(
          "Cannot connect to the server. Please check that Django is running."
        );
      }

      setMessageType("error");
    } finally {
      setIsLoading(false);
    }
  };

  const switchMode = () => {
    setIsRegister(!isRegister);
    setMessage("");
    setMessageType("");
    setShowPassword(false);
    setShowConfirmPassword(false);
  };

  return (
    <div className="auth-page">
      <header className="auth-navbar">
        <Link to="/" className="auth-brand">
          <span className="auth-brand-icon">
            <Recycle size={24} />
          </span>
          <span>Eco<span>Wise</span></span>
        </Link>

        <Link to="/" className="back-home">
          Back to Home
        </Link>
      </header>

      <main className="auth-container">
        <section className="auth-intro">
          <div className="auth-intro-content">
            <span className="auth-label">
              <Leaf size={15} /> JOIN THE GREEN MOVEMENT
            </span>

            <h1>
              Give waste a
              <br />
              <span>second life.</span>
            </h1>

            <p>
              Discover smarter ways to reuse household waste.
              Join EcoWise and take a small step towards a sustainable future.
            </p>

            <div className="auth-benefits">
              <div>
                <span><ShieldCheck size={19} /></span>
                <div>
                  <strong>Smart Waste Management</strong>
                  <small>Make informed waste decisions.</small>
                </div>
              </div>

              <div>
                <span><Leaf size={19} /></span>
                <div>
                  <strong>Creative Reuse Ideas</strong>
                  <small>Find new purposes for old things.</small>
                </div>
              </div>
            </div>
          </div>

          <div className="auth-decoration">
            <span>🌱</span>
            <span>♻️</span>
            <span>🍃</span>
          </div>
        </section>

        <section className="auth-form-section">
          <div className="auth-card">
            <div className="auth-card-heading">
              <span className="auth-small-label">
                {isRegister ? "CREATE YOUR ACCOUNT" : "WELCOME BACK"}
              </span>

              <h2>
                {isRegister ? "Create Account" : "Welcome Back!"}
              </h2>

              <p>
                {isRegister
                  ? "Join us and start your sustainable journey."
                  : "Sign in to continue your journey with EcoWise."}
              </p>
            </div>

            <form onSubmit={handleSubmit} className="auth-form">
              {isRegister && (
                <div className="form-group">
                  <label htmlFor="fullName">Full Name</label>
                  <div className="input-wrapper">
                    <UserRound size={19} />
                    <input
                      id="fullName"
                      name="fullName"
                      type="text"
                      placeholder="Enter your full name"
                      value={formData.fullName}
                      onChange={handleChange}
                      autoComplete="name"
                      required
                    />
                  </div>
                </div>
              )}

              <div className="form-group">
                <label htmlFor="email">Email Address</label>
                <div className="input-wrapper">
                  <Mail size={19} />
                  <input
                    id="email"
                    name="email"
                    type="email"
                    placeholder="Enter your email"
                    value={formData.email}
                    onChange={handleChange}
                    autoComplete="email"
                    required
                  />
                </div>
              </div>

              <div className="form-group">
                <label htmlFor="password">Password</label>
                <div className="input-wrapper">
                  <LockKeyhole size={19} />
                  <input
                    id="password"
                    name="password"
                    type={showPassword ? "text" : "password"}
                    placeholder="Enter your password"
                    value={formData.password}
                    onChange={handleChange}
                    autoComplete={
                      isRegister ? "new-password" : "current-password"
                    }
                    required
                  />
                  <button
                    type="button"
                    className="password-toggle"
                    onClick={() => setShowPassword(!showPassword)}
                    aria-label="Toggle password visibility"
                  >
                    {showPassword ? <EyeOff size={19} /> : <Eye size={19} />}
                  </button>
                </div>
              </div>

              {isRegister && (
                <div className="form-group">
                  <label htmlFor="confirmPassword">Confirm Password</label>
                  <div className="input-wrapper">
                    <LockKeyhole size={19} />
                    <input
                      id="confirmPassword"
                      name="confirmPassword"
                      type={showConfirmPassword ? "text" : "password"}
                      placeholder="Confirm your password"
                      value={formData.confirmPassword}
                      onChange={handleChange}
                      autoComplete="new-password"
                      required
                    />
                    <button
                      type="button"
                      className="password-toggle"
                      onClick={() =>
                        setShowConfirmPassword(!showConfirmPassword)
                      }
                      aria-label="Toggle confirm password visibility"
                    >
                      {showConfirmPassword ? (
                        <EyeOff size={19} />
                      ) : (
                        <Eye size={19} />
                      )}
                    </button>
                  </div>
                </div>
              )}

              {!isRegister && (
                <div className="form-options">
                  <label className="remember-option">
                    <input type="checkbox" />
                    Remember me
                  </label>
                  <button
                    type="button"
                    className="forgot-button"
                    onClick={() => {
                      setMessage(
                        "Password recovery will be implemented later."
                      );
                      setMessageType("error");
                    }}
                  >
                    Forgot password?
                  </button>
                </div>
              )}

              {message && (
                <div
                  className="auth-message"
                  role="status"
                  aria-live="polite"
                  data-type={messageType}
                >
                  {message}
                </div>
              )}

              <button
                type="submit"
                className="auth-submit"
                disabled={isLoading}
              >
                {isLoading
                  ? "Please wait..."
                  : isRegister
                    ? "Create Account"
                    : "Sign In"}
                {!isLoading && <ArrowRight size={18} />}
              </button>
            </form>

            <div className="auth-switch">
              {isRegister
                ? "Already have an account?"
                : "Don't have an account?"}
              <button type="button" onClick={switchMode}>
                {isRegister ? "Sign In" : "Create Account"}
              </button>
            </div>

            <div className="auth-security">
              <ShieldCheck size={16} />
              Your information will be securely handled.
            </div>
          </div>
        </section>
      </main>

      <footer className="auth-footer">
        AI-Based Household Waste Reuse Recommendation System
      </footer>
    </div>
  );
}

export default Login;
