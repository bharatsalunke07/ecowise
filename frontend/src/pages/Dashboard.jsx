
import { Link, useNavigate } from "react-router-dom";
import { useEffect, useState } from "react";

import {
  Recycle,
  LayoutDashboard,
  Lightbulb,
  History,
  UserRound,
  LogOut,
  Leaf,
  ScanSearch,
  ArrowRight,
  CheckCircle2,
} from "lucide-react";

import API from "../services/api";
import "./Dashboard.css";

function Dashboard() {
  const navigate = useNavigate();

  const [profile, setProfile] = useState(null);
  const [profileLoading, setProfileLoading] = useState(true);

  useEffect(() => {
    const fetchProfile = async () => {
      try {
        const response = await API.get("accounts/profile/");
        setProfile(response.data);
      } catch (error) {
        console.error("Failed to load profile:", error);

        if (error.response?.status === 401) {
          localStorage.removeItem("accessToken");
          localStorage.removeItem("refreshToken");
          navigate("/login", { replace: true });
        }
      } finally {
        setProfileLoading(false);
      }
    };

    fetchProfile();
  }, [navigate]);

  const handleLogout = () => {
    localStorage.removeItem("accessToken");
    localStorage.removeItem("refreshToken");
    navigate("/login");
  };

  return (
    <div className="dashboard-page">

      {/* Sidebar */}
      <aside className="dashboard-sidebar">

        <Link to="/" className="dashboard-brand">
          <Recycle size={26} />
          <span>EcoWise</span>
        </Link>

        <nav className="dashboard-nav">

          <a href="#overview" className="active">
            <LayoutDashboard size={19} />
            Overview
          </a>

          <Link to="/waste-categories">
            <Recycle size={19} />
            Waste Categories
          </Link>

          <Link to="/waste-detection">
            <ScanSearch size={19} />
            Waste Detection
          </Link>

          <Link to="/waste-detection">
            <Lightbulb size={19} />
            Recommendations
          </Link>

          <Link to="/detection-history">
            <History size={19} />
            History
          </Link>

          <a href="#profile">
            <UserRound size={19} />
            My Profile
          </a>

        </nav>

        <button
          className="dashboard-logout"
          onClick={handleLogout}
        >
          <LogOut size={19} />
          Logout
        </button>

      </aside>

      {/* Main Dashboard */}
      <main className="dashboard-main" id="overview">

        {/* Header */}
        <header className="dashboard-header">

          <div>

            <span className="dashboard-label">
              <Leaf size={15} />
              ECO-FRIENDLY LIVING
            </span>

            <h1>
              Welcome
              {profile?.full_name
                ? `, ${profile.full_name}`
                : " to EcoWise"}!
            </h1>

            <p>
              {profileLoading
                ? "Loading your profile..."
                : profile?.email || "Welcome to your dashboard"}
            </p>

            <p>
              Your journey towards smarter waste management starts here.
            </p>

          </div>

          <div className="dashboard-user">
            <UserRound size={22} />
          </div>

        </header>

        {/* Welcome Banner */}
        <section className="dashboard-welcome">

          <div>
            <span>MAKE EVERY ITEM COUNT</span>

            <h2>Give your waste a second life.</h2>

            <p>
              Discover how everyday household waste can become
              something useful through smart recommendations.
            </p>
          </div>

          <div className="welcome-icon">♻️</div>

        </section>

        {/* Features */}
        <section className="dashboard-section">

          <h2>Explore EcoWise</h2>

          <p>Choose what you would like to do today.</p>

          <div className="dashboard-cards">

            {/* Waste Detection */}
            <article className="dashboard-card" id="detection">

              <span className="dashboard-card-icon">
                <ScanSearch size={25} />
              </span>

              <h3>Waste Detection</h3>

              <p>
                Upload a household waste image and identify
                its category using AI.
              </p>

              

              <Link to="/waste-detection" className="dashboard-card-action">
                Start Detection <ArrowRight size={17} />
              </Link>

            </article>

            {/* Recommendations */}
            <article
              className="dashboard-card"
              id="recommendations"
            >

              <span className="dashboard-card-icon">
                <Lightbulb size={25} />
              </span>

              <h3>Reuse Recommendations</h3>

              <p>
                Discover creative reuse ideas, recycling tips
                and responsible disposal methods.
              </p>

              

              <Link to="/waste-detection" className="dashboard-card-action">
                Explore Recommendations <ArrowRight size={17} />
              </Link>

            </article>

            {/* Activity History */}
            <article className="dashboard-card" id="history">

              <span className="dashboard-card-icon">
                <History size={25} />
              </span>

              <h3>Activity History</h3>

              <p>
                Review your previous waste detection results
                and uploaded images.
              </p>

              

              <Link to="/detection-history" className="dashboard-card-action">
                View History <ArrowRight size={17} />
              </Link>

            </article>

            {/* My Profile */}
            <article className="dashboard-card" id="profile">

              <div className="dashboard-card-icon">
                <UserRound size={24} />
              </div>

              <h3>My Profile</h3>

              <p>View your registered account information.</p>

              <div className="profile-details">

                <p>
                  <strong>Full Name:</strong>{" "}
                  {profile?.full_name || "Not available"}
                </p>

                <p>
                  <strong>Email:</strong>{" "}
                  {profile?.email || "Not available"}
                </p>

                <p>
                  <strong>Username:</strong>{" "}
                  {profile?.username || "Not available"}
                </p>

              </div>

              

            </article>

          </div>

        </section>

      </main>

    </div>
  );
}

export default Dashboard;
