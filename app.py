import streamlit as st
from PIL import Image
import os

# Set page config
st.set_page_config(
    page_title="DHOUSE Real Estate",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Image paths (from previous generation steps)
HERO_IMAGE_PATH = r"C:\Users\user\.gemini\antigravity\brain\51a7c997-9e8b-49a7-9e05-9f317d50e9b1\hero_house_1778262417564.png"
VILLA_IMAGE_PATH = r"C:\Users\user\.gemini\antigravity\brain\51a7c997-9e8b-49a7-9e05-9f317d50e9b1\modern_villa_1778262437660.png"

# Custom CSS
st.markdown(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    .stApp {{
        background-color: #0d0914;
        color: #ffffff;
        font-family: 'Inter', sans-serif;
    }}
    
    header {{visibility: hidden;}}
    footer {{visibility: hidden;}}
    
    /* Navbar */
    .navbar {{
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 1.5rem 5rem;
        background-color: transparent;
        position: sticky;
        top: 0;
        z-index: 1000;
        backdrop-filter: blur(10px);
    }}
    .nav-logo {{
        font-size: 1.5rem;
        font-weight: 700;
        letter-spacing: 1px;
    }}
    .nav-links {{
        display: flex;
        gap: 2.5rem;
    }}
    .nav-links a {{
        color: #a09da6;
        text-decoration: none;
        font-size: 0.95rem;
        transition: color 0.3s;
    }}
    .nav-links a:hover {{
        color: #ffffff;
    }}
    .contact-btn {{
        background-color: #8c5a45;
        color: white;
        padding: 0.6rem 1.8rem;
        border-radius: 30px;
        font-weight: 500;
        border: none;
        cursor: pointer;
    }}

    /* Hero */
    .hero-section {{
        text-align: center;
        padding: 5rem 2rem 2rem;
    }}
    .hero-subtitle {{
        color: #a09da6;
        text-transform: uppercase;
        letter-spacing: 4px;
        font-size: 0.8rem;
        margin-bottom: 1.5rem;
    }}
    .hero-title {{
        font-size: 4rem;
        font-weight: 700;
        line-height: 1.1;
        margin-bottom: 1.5rem;
    }}
    .hero-desc {{
        max-width: 700px;
        margin: 0 auto 3rem;
        color: #a09da6;
        font-size: 1.1rem;
    }}

    /* House Cards */
    .house-card {{
        background-color: #1a1523;
        border-radius: 15px;
        overflow: hidden;
        border: 1px solid rgba(255,255,255,0.05);
        margin-bottom: 2rem;
        transition: transform 0.3s;
    }}
    .house-card:hover {{
        transform: translateY(-10px);
    }}
    .house-content {{
        padding: 1.5rem;
    }}
    .house-title {{
        font-size: 1.2rem;
        font-weight: 600;
        margin-bottom: 0.5rem;
    }}
    .house-price {{
        font-size: 1.1rem;
        font-weight: 700;
        color: #ffffff;
    }}

    /* Feature Card */
    .feature-card {{
        background-color: #1a1523;
        padding: 2.5rem;
        border-radius: 15px;
        border: 1px solid rgba(255,255,255,0.05);
        height: 100%;
    }}

    /* Search Bar Overlay */
    .search-overlay {{
        background: rgba(26, 21, 35, 0.9);
        backdrop-filter: blur(20px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 50px;
        padding: 1.5rem 3rem;
        display: flex;
        align-items: center;
        justify-content: space-between;
        width: 80%;
        margin: -4rem auto 4rem;
        position: relative;
        z-index: 20;
    }}

    /* Testimonials */
    .testimonial-card {{
        background-color: #16121d;
        padding: 2rem;
        border-radius: 15px;
        border: 1px solid rgba(255,255,255,0.03);
    }}

    /* Responsive */
    @media (max-width: 768px) {{
        .hero-title {{ font-size: 2.5rem; }}
        .navbar {{ padding: 1rem 2rem; }}
        .nav-links {{ display: none; }}
    }}
</style>
""", unsafe_allow_html=True)

# --- Navbar ---
st.markdown("""
<div class="navbar">
    <div class="nav-logo">DHOUSE</div>
    <div class="nav-links">
        <a href="#">Home</a>
        <a href="#">Buyers</a>
        <a href="#">Sellers</a>
        <a href="#">Blogs</a>
        <a href="#">About</a>
    </div>
    <button class="contact-btn">Contact us</button>
</div>
""", unsafe_allow_html=True)

# --- Hero Section ---
st.markdown("""
<div class="hero-section">
    <div class="hero-subtitle">REAL ESTATE</div>
    <div class="hero-title">Unlock Your Future Find Your<br>Perfect Property</div>
    <p class="hero-desc">At The DHOUSE, we offer a seamless blend of modern sophistication and serene ambiance, providing you with an unparalleled living experience.</p>
</div>
""", unsafe_allow_html=True)

# Hero Button
h_col1, h_col2, h_col3 = st.columns([1, 0.3, 1])
with h_col2:
    st.button("Explore Now →", use_container_width=True)

# Hero Image
if os.path.exists(HERO_IMAGE_PATH):
    img = Image.open(HERO_IMAGE_PATH)
    st.image(img, use_container_width=True)
else:
    st.image("https://images.unsplash.com/photo-1600585154340-be6161a56a0c?auto=format&fit=crop&w=1200&q=80", use_container_width=True)

# Search Bar (Simulated Overlay)
st.markdown("""
<div class="search-overlay">
    <div style="flex: 1;">
        <div style="font-size: 0.8rem; font-weight: 600; color: #a09da6;">Location</div>
        <div style="font-size: 1rem; color: white;">Long Beach, California</div>
    </div>
    <div style="width: 1px; height: 40px; background: rgba(255,255,255,0.1); margin: 0 2rem;"></div>
    <div style="flex: 1;">
        <div style="font-size: 0.8rem; font-weight: 600; color: #a09da6;">Pricing</div>
        <div style="font-size: 1rem; color: white;">$10,000 - $50,000</div>
    </div>
    <div style="margin-left: 2rem;">
        <button style="background: #8c5a45; border: none; width: 50px; height: 50px; border-radius: 50%; color: white; font-size: 1.2rem; cursor: pointer;">🔍</button>
    </div>
</div>
""", unsafe_allow_html=True)

# --- Partner Logos ---
st.write("")
st.markdown("<div style='display: flex; justify-content: space-around; padding: 4rem 0; opacity: 0.5;'><h3>waverio</h3><h3>SquareStone</h3><h3>martino</h3><h3>Virogan</h3><h3>VERTEX</h3></div>", unsafe_allow_html=True)

# --- Approach & Stats ---
st.write("---")
ap_col1, ap_col2 = st.columns([1, 1])

with ap_col1:
    st.markdown("<h1 style='font-size: 6rem; margin: 0;'>40%</h1>", unsafe_allow_html=True)
    st.markdown("<p style='font-size: 1.2rem;'>40% Lead Up From Last Year 2024</p>", unsafe_allow_html=True)
    st.markdown("""
    <div style="display: flex; margin-top: 2rem;">
        <img src="https://i.pravatar.cc/100?u=1" style="width: 50px; height: 50px; border-radius: 50%; border: 2px solid #0d0914;">
        <img src="https://i.pravatar.cc/100?u=2" style="width: 50px; height: 50px; border-radius: 50%; border: 2px solid #0d0914; margin-left: -15px;">
        <img src="https://i.pravatar.cc/100?u=3" style="width: 50px; height: 50px; border-radius: 50%; border: 2px solid #0d0914; margin-left: -15px;">
        <img src="https://i.pravatar.cc/100?u=4" style="width: 50px; height: 50px; border-radius: 50%; border: 2px solid #0d0914; margin-left: -15px;">
    </div>
    """, unsafe_allow_html=True)

with ap_col2:
    st.markdown("<div style='padding-left: 2rem;'>", unsafe_allow_html=True)
    st.subheader("Our Approach")
    st.write("In Every And We Do Best Strategy To Get More Leads Than Ever.")
    st.button("Contact Us →", key="btn_approach")
    st.markdown("<p style='font-style: italic; margin-top: 3rem;'>'There Our Team Great Amazing Work We Got More Than 2X Leads And We Get Nice Project.'</p>", unsafe_allow_html=True)
    st.markdown("<strong>Devil, Senior Architecture</strong>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

# --- Features ---
st.write("---")
st.markdown("<h2 style='text-align: center; margin-bottom: 1rem;'>Why we are the best<br>in the market</h2>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; margin-bottom: 4rem;'>Our core values guide every aspect of our operations and reflect our commitment to creating</p>", unsafe_allow_html=True)

f_col1, f_col2, f_col3 = st.columns(3)
with f_col1:
    st.markdown('<div class="feature-card"><h3>Experience Expertise</h3><p>Trust us to guide you through every step of your real estate journey, ensuring a seamless experience.</p></div>', unsafe_allow_html=True)
with f_col2:
    st.markdown('<div class="feature-card"><h3>Integrity</h3><p>Honesty and transparency are at the core of our values. You can trust us to provide reliable advice.</p></div>', unsafe_allow_html=True)
with f_col3:
    st.markdown('<div class="feature-card"><h3>Personalized Service</h3><p>We believe in tailor-made solutions. Your needs are unique, and we craft strategies that align.</p></div>', unsafe_allow_html=True)

# --- Real Estate Experts / House Cards ---
st.write("---")
st.markdown("<h2>Experts dedicated to your<br>Real Estate success</h2>", unsafe_allow_html=True)

p_col1, p_col2 = st.columns(2)

with p_col1:
    if os.path.exists(VILLA_IMAGE_PATH):
        st.image(VILLA_IMAGE_PATH, use_container_width=True)
    else:
        st.image("https://images.unsplash.com/photo-1512917774080-9991f1c4c750?auto=format&fit=crop&w=600&q=80", use_container_width=True)
    st.markdown('<div class="house-content"><h4>Duplex House</h4><p>123 Main Street, Phoenix, Arizona 12344</p><p class="house-price">$2,738,153</p></div>', unsafe_allow_html=True)

with p_col2:
    st.image("https://images.unsplash.com/photo-1580587771525-78b9dba3b914?auto=format&fit=crop&w=600&q=80", use_container_width=True)
    st.markdown('<div class="house-content"><h4>Modern Villa</h4><p>456 Oak Ave, Austin, Texas 78701</p><p class="house-price">$3,150,000</p></div>', unsafe_allow_html=True)

# --- CTA ---
st.write("---")
st.markdown("<div style='text-align: center; padding: 5rem 0;'>", unsafe_allow_html=True)
st.markdown("<h2 style='font-size: 3rem;'>Let's Start Your Real Estate<br>Journey Today</h2>", unsafe_allow_html=True)
st.button("Contact Us →", key="footer_cta")
st.markdown("</div>", unsafe_allow_html=True)

# Footer
st.markdown("<div style='text-align: center; padding: 2rem; border-top: 1px solid rgba(255,255,255,0.05); color: #a09da6;'>© 2024 DHOUSE Real Estate. All rights reserved.</div>", unsafe_allow_html=True)
