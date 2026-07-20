import streamlit as st
import pickle
import pandas as pd
import requests

# ─── Page Config ───
st.set_page_config(
    page_title="CineMatch — Movie Recommender",
    page_icon="🎬",
    layout="wide",
)

# ─── Custom CSS ───
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');

    /* Global */
    .stApp {
        background: linear-gradient(135deg, #0f0c29 0%, #1a1a2e 40%, #16213e 100%);
        font-family: 'Inter', sans-serif;
    }

    /* Hide default Streamlit branding */
    #MainMenu, footer, header { visibility: hidden; }

    /* Hero Header */
    .hero {
        text-align: center;
        padding: 2rem 0 1rem 0;
    }
    .hero h1 {
        font-size: 3rem;
        font-weight: 900;
        background: linear-gradient(135deg, #e94560, #f5a623, #e94560);
        background-size: 200% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: shine 3s ease-in-out infinite;
        margin-bottom: 0.25rem;
        letter-spacing: -1px;
    }
    @keyframes shine {
        0%, 100% { background-position: 0% center; }
        50% { background-position: 100% center; }
    }
    .hero p {
        color: #8892b0;
        font-size: 1.1rem;
        font-weight: 300;
    }

    /* Selectbox styling */
    .stSelectbox label {
        color: #ccd6f6 !important;
        font-weight: 600;
        font-size: 1rem;
        letter-spacing: 0.5px;
    }
    .stSelectbox > div > div {
        background: rgba(255,255,255,0.05) !important;
        border: 1px solid rgba(233,69,96,0.3) !important;
        border-radius: 12px !important;
        color: #e6f1ff !important;
        transition: all 0.3s ease;
    }
    .stSelectbox > div > div:hover {
        border-color: #e94560 !important;
        box-shadow: 0 0 20px rgba(233,69,96,0.15);
    }

    /* Button styling */
    .stButton > button {
        background: linear-gradient(135deg, #e94560, #c81d4e) !important;
        color: white !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 0.6rem 2.5rem !important;
        font-weight: 700 !important;
        font-size: 1rem !important;
        letter-spacing: 0.5px;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 15px rgba(233,69,96,0.3) !important;
    }
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 25px rgba(233,69,96,0.45) !important;
    }

    /* Movie Card */
    .movie-card {
        background: rgba(255,255,255,0.04);
        border: 1px solid rgba(255,255,255,0.08);
        border-radius: 16px;
        padding: 0.75rem;
        text-align: center;
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        backdrop-filter: blur(10px);
        height: 100%;
    }
    .movie-card:hover {
        transform: translateY(-8px);
        border-color: rgba(233,69,96,0.4);
        box-shadow: 0 20px 40px rgba(0,0,0,0.3), 0 0 30px rgba(233,69,96,0.1);
    }
    .movie-card img {
        border-radius: 12px;
        width: 100%;
        aspect-ratio: 2/3;
        object-fit: cover;
    }
    .movie-card .movie-title {
        color: #e6f1ff;
        font-weight: 600;
        font-size: 0.85rem;
        margin-top: 0.75rem;
        line-height: 1.3;
        min-height: 2.4rem;
    }
    .movie-card .movie-id-badge {
        display: inline-block;
        background: rgba(233,69,96,0.15);
        color: #e94560;
        font-size: 0.65rem;
        padding: 0.2rem 0.6rem;
        border-radius: 20px;
        margin-top: 0.5rem;
        font-weight: 500;
    }

    /* No poster placeholder */
    .no-poster {
        background: linear-gradient(135deg, #1a1a2e, #16213e);
        border-radius: 12px;
        width: 100%;
        aspect-ratio: 2/3;
        display: flex;
        align-items: center;
        justify-content: center;
        flex-direction: column;
        border: 1px dashed rgba(255,255,255,0.1);
    }
    .no-poster span.icon {
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
    }
    .no-poster span.text {
        color: #8892b0;
        font-size: 0.75rem;
    }

    /* Section Divider */
    .section-divider {
        border: none;
        height: 1px;
        background: linear-gradient(to right, transparent, rgba(233,69,96,0.3), transparent);
        margin: 2rem 0;
    }

    /* Results header */
    .results-header {
        text-align: center;
        margin-bottom: 1.5rem;
    }
    .results-header h2 {
        color: #ccd6f6;
        font-weight: 700;
        font-size: 1.5rem;
    }
    .results-header p {
        color: #8892b0;
        font-size: 0.9rem;
    }

    /* Spinner */
    .stSpinner > div {
        border-top-color: #e94560 !important;
    }

    /* Streamlit images - remove extra padding */
    .stImage {
        border-radius: 12px;
        overflow: hidden;
    }
</style>
""", unsafe_allow_html=True)

# ─── Check TMDB API Connectivity (once per session) ───
@st.cache_data(ttl=300, show_spinner=False)
def check_api_connectivity():
    """Quick check if TMDB API is reachable."""
    try:
        r = requests.get(
            "https://api.themoviedb.org/3/movie/550?api_key=580b78ada0ccf69e8e17e8336fc658db",
            timeout=1.5
        )
        return r.status_code == 200
    except Exception:
        return False

api_available = check_api_connectivity()

# ─── Poster Fetching ───
@st.cache_data(ttl=3600, show_spinner=False)
def fetch_poster(movie_id):
    if not api_available:
        return None
    try:
        response = requests.get(
            "https://api.themoviedb.org/3/movie/{}?api_key=580b78ada0ccf69e8e17e8336fc658db".format(movie_id),
            timeout=2
        )
        data = response.json()
        if 'poster_path' in data and data['poster_path']:
            return "https://image.tmdb.org/t/p/w500/" + data['poster_path']
    except Exception:
        pass
    return None

# ─── Recommendation Engine ───
def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
    
    recommended_movies = []
    recommended_movie_ids = []
    for i in movies_list:
        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_movie_ids.append(movies.iloc[i[0]].movie_id)
    return recommended_movies, recommended_movie_ids

# ─── Load Data ───
movie_dict = pickle.load(open('movies_dict.pkl', 'rb'))
movies = pd.DataFrame(movie_dict)
similarity = pickle.load(open('similarity.pkl', 'rb'))

# ─── Hero Section ───
st.markdown("""
<div class="hero">
    <h1>🎬 CineMatch</h1>
    <p>Discover your next favorite movie with AI-powered recommendations</p>
</div>
<hr class="section-divider">
""", unsafe_allow_html=True)

# ─── Movie Selection ───
selected_movie_name = st.selectbox(
    '🔍  Search or pick a movie',
    movies['title'].values
)

# Center the button
col_left, col_center, col_right = st.columns([3, 2, 3])
with col_center:
    recommend_clicked = st.button('🚀  Get Recommendations', use_container_width=True)

# ─── Show Recommendations ───
if recommend_clicked:
    with st.spinner('🎯 Finding the best matches for you...'):
        names, movie_ids = recommend(selected_movie_name)
    
    st.markdown("""
    <hr class="section-divider">
    <div class="results-header">
        <h2>✨ Top Picks For You</h2>
        <p>Based on your selection of <strong style="color:#e94560;">{}</strong></p>
    </div>
    """.format(selected_movie_name), unsafe_allow_html=True)

    cols = st.columns(5, gap="medium")
    for idx, col in enumerate(cols):
        with col:
            poster_url = fetch_poster(movie_ids[idx])
            if poster_url:
                st.image(poster_url, use_container_width=True)
            else:
                st.markdown(
                    "<div style='background:linear-gradient(135deg,#1a1a2e,#16213e);"
                    "border-radius:12px;aspect-ratio:2/3;display:flex;align-items:center;"
                    "justify-content:center;flex-direction:column;border:1px dashed rgba(255,255,255,0.1);'>"
                    "<span style='font-size:2.5rem;'>🎥</span>"
                    "<span style='color:#8892b0;font-size:0.75rem;'>Poster unavailable</span>"
                    "</div>",
                    unsafe_allow_html=True
                )
            st.markdown(
                f"<p style='color:#e6f1ff;font-weight:600;font-size:0.85rem;text-align:center;"
                f"margin-top:0.5rem;line-height:1.3;'>{names[idx]}</p>"
                f"<p style='text-align:center;'>"
                f"<span style='background:rgba(233,69,96,0.15);color:#e94560;font-size:0.65rem;"
                f"padding:0.2rem 0.6rem;border-radius:20px;font-weight:500;'>"
                f"TMDB #{movie_ids[idx]}</span></p>",
                unsafe_allow_html=True
            )

    # API status notice
    if not api_available:
        st.markdown("---")
        st.info("📡 **TMDB API is currently unreachable** from your network. Movie names are shown, but posters cannot be loaded. Try using a VPN or switching to a mobile hotspot.")