import streamlit as st
import base64

# Set page config
st.set_page_config(
    page_title="DHOUSE Real Estate",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS to mimic the provided design
st.markdown("""
<style>
    /* Base styling to override Streamlit defaults */
    .stApp {
        background-color: #0d0914;
        color: #ffffff;
        font-family: 'Inter', sans-serif;
    }
    
    /* Hide top bar and footer */
    header {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Typography */
    h1, h2, h3, h4, h5, h6 {
        color: #ffffff !important;
        font-family: 'Inter', sans-serif;
    }
    
    p {
        color: #a09da6 !important;
    }

    /* Navbar */
    .navbar {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 1rem 2rem;
        background-color: #0d0914;
        border-bottom: 1px solid rgba(255,255,255,0.05);
    }
    .nav-logo {
        font-size: 1.5rem;
        font-weight: 700;
        color: white;
    }
    .nav-links {
        display: flex;
        gap: 2rem;
    }
    .nav-links span {
        color: #a09da6;
        cursor: pointer;
        font-size: 0.9rem;
    }
    .nav-btn {
        background-color: #8c5a45;
        color: white;
        padding: 0.5rem 1.2rem;
        border-radius: 20px;
        text-decoration: none;
        font-weight: 500;
        border: none;
        cursor: pointer;
    }

    /* Hero Section */
    .hero-container {
        text-align: center;
        padding: 4rem 2rem 2rem;
    }
    .hero-subtitle {
        color: #a09da6;
        text-transform: uppercase;
        letter-spacing: 2px;
        font-size: 0.8rem;
    }
    .hero-title {
        font-size: 3.5rem;
        font-weight: 700;
        margin: 1rem 0;
        line-height: 1.2;
    }
    .hero-desc {
        max-width: 600px;
        margin: 0 auto 2rem;
    }
    
    /* Cards */
    .custom-card {
        background-color: #1a1523;
        border-radius: 12px;
        padding: 2rem;
        border: 1px solid rgba(255,255,255,0.02);
        height: 100%;
    }
    
    /* Stats */
    .stat-num {
        font-size: 4rem;
        font-weight: 700;
        color: white;
        margin: 0;
        line-height: 1;
    }
    
    /* Buttons */
    .stButton>button {
        background-color: #8c5a45;
        color: white;
        border-radius: 30px;
        border: none;
        padding: 0.5rem 2rem;
    }
    .stButton>button:hover {
        background-color: #a36951;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# --- Navbar ---
st.markdown("""
<div class="navbar">
    <div class="nav-logo">DHOUSE</div>
    <div class="nav-links">
        <span>Home</span>
        <span>Buyers</span>
        <span>Sellers</span>
        <span>Blogs</span>
        <span>About</span>
    </div>
    <button class="nav-btn">Contact us</button>
</div>
""", unsafe_allow_html=True)

# --- Hero Section ---
st.markdown("""
<div class="hero-container">
    <div class="hero-subtitle">REAL ESTATE</div>
    <div class="hero-title">Unlock Your Future Find Your<br>Perfect Property</div>
    <div class="hero-desc">At The DHOUSE, we offer a seamless blend of modern sophistication and serene ambiance, providing you with an unparalleled living experience.</div>
</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns([1, 0.2, 1])
with col2:
    st.button("Explore Now →", key="explore_btn")

# --- Search Bar area (simulated) ---
st.write("---")
s_col1, s_col2, s_col3 = st.columns([2, 2, 1])
with s_col1:
    st.selectbox("Location", ["Long Beach, California", "Los Angeles", "San Francisco"])
with s_col2:
    st.selectbox("Pricing", ["$10000 - $50000", "$50000 - $100000", "$100000+"])
with s_col3:
    st.button("🔍 Search")

st.write("---")

# --- Stats & Approach ---
col_stat, col_approach = st.columns(2)

with col_stat:
    st.markdown('<p class="stat-num">40%</p>', unsafe_allow_html=True)
    st.markdown('<p>40% Lead Up<br>From Last Year 2024</p>', unsafe_allow_html=True)

with col_approach:
    st.subheader("Our Approach")
    st.markdown("<p>In Every And We Do Best Strategy To Get More Leads Than Ever.</p>", unsafe_allow_html=True)
    st.button("Contact Us →", key="contact_approach")
    st.markdown("<p><em>There Our Team Great Amazing Work We Got More Than 2X Leads And We Get Nice Project.</em></p>", unsafe_allow_html=True)
    st.markdown("<p><strong>Devil, Senior Architecture</strong></p>", unsafe_allow_html=True)

st.write("---")

# --- Features Section ---
st.markdown("<h2 style='text-align: center;'>Why we are the best<br>in the market</h2>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; margin-bottom: 3rem;'>Our core values guide every aspect of our operations and reflect our commitment to creating</p>", unsafe_allow_html=True)

f_col1, f_col2, f_col3 = st.columns(3)

with f_col1:
    st.markdown("""
    <div class="custom-card">
        <h4>Experience Expertise</h4>
        <p>Trust us to guide you through every step of your real estate journey, ensuring a seamless experience and maximizing your investment potential.</p>
    </div>
    """, unsafe_allow_html=True)

with f_col2:
    st.markdown("""
    <div class="custom-card">
        <h4>Integrity</h4>
        <p>Honesty and transparency are at the core of our values. You can trust us to provide reliable advice and guidance throughout the process.</p>
    </div>
    """, unsafe_allow_html=True)

with f_col3:
    st.markdown("""
    <div class="custom-card">
        <h4>Personalized Service</h4>
        <p>We believe in tailor-made solutions. Your needs are unique, and we craft strategies that align perfectly with your goals.</p>
    </div>
    """, unsafe_allow_html=True)

# --- CTA ---
st.write("---")
st.markdown("<h2 style='text-align: center;'>Let's Start Your Real Estate<br>Journey Today</h2>", unsafe_allow_html=True)
c1, c2, c3 = st.columns([1, 0.2, 1])
with c2:
    st.button("Contact Us →", key="final_cta")

