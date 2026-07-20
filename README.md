# 🎬 CineMatch - AI Movie Recommender System

![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2C2D72?style=for-the-badge&logo=pandas&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-%23F7931E.svg?style=for-the-badge&logo=scikit-learn&logoColor=white)

CineMatch is a content-based movie recommendation system built using Python, Scikit-learn, and Streamlit. It suggests 5 similar movies based on your selection and fetches their posters dynamically using the TMDB API.

### 🌐 Live Demo
You can try out the live web app here: **[CineMatch Live Demo](https://movie-recommender-system-v3.streamlit.app/)**

---

## ✨ Features
- **Content-Based Filtering**: Recommends movies based on similarity in genres, cast, crew, and plot.
- **TMDB API Integration**: Automatically fetches high-quality movie posters.
- **Modern UI**: A premium, glassmorphism-styled dark UI built entirely in Streamlit.
- **Fast & Responsive**: Optimized with `st.cache_data` and quick API status checks.

---

## 🛠️ Installation & Setup (Local)

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Ratan10067/movie-recommender-system.git
   cd movie-recommender-system
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On macOS/Linux
   # venv\Scripts\activate   # On Windows
   ```

3. **Install the dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the Streamlit app:**
   ```bash
   streamlit run app.py
   ```

---

## 📊 Dataset & Model
- The recommendation engine was trained on the [TMDB 5000 Movie Dataset](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata).
- Similarity scores were pre-computed using **Cosine Similarity** on text vectors (TF-IDF/CountVectorizer) and saved as `similarity.pkl`.
- Because `similarity.pkl` is large (184MB), it is tracked using **Git LFS**.

---

## 🔑 TMDB API Key
This project requires a TMDB API key to fetch posters. If you plan to fork and deploy this project:
1. Get a free API key from [The Movie Database (TMDB)](https://www.themoviedb.org/settings/api).
2. Set it up in Streamlit Secrets or as an environment variable (`TMDB_API_KEY`).

---
*Created by [Ratan10067](https://github.com/Ratan10067)*
