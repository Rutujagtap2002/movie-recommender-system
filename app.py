import pickle
import streamlit as st
import requests

# ---------------- Load Data (FIXED PATH) ----------------
movies = pickle.load(open('movie_list.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

st.set_page_config(page_title="Movie Recommender", layout="wide")

# ---------------- Fetch Poster ----------------
def fetch_poster(movie_id):
    try:
        url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US"
        data = requests.get(url).json()
        poster_path = data.get('poster_path')

        if poster_path:
            return "https://image.tmdb.org/t/p/w500/" + poster_path
        else:
            return "https://via.placeholder.com/500"
    except:
        return "https://via.placeholder.com/500"


# ---------------- Recommendation Function ----------------
def recommend(movie):

    # safe matching
    match = movies[movies['title'].str.lower() == movie.lower()]

    if match.empty:
        return [], []

    index = match.index[0]

    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])

    names = []
    posters = []

    for i in distances[1:6]:
        idx = i[0]
        names.append(movies.iloc[idx].title)
        posters.append(fetch_poster(movies.iloc[idx].movie_id))

    return names, posters


# ---------------- UI ----------------
st.title("🎬 Movie Recommender System")

movie_list = movies['title'].values
selected_movie = st.selectbox("Select a movie", movie_list)

if st.button("Show Recommendation"):

    names, posters = recommend(selected_movie)

    if len(names) == 0:
        st.error("No recommendation found ❌")
    else:
        cols = st.columns(5)

        for i in range(5):
            with cols[i]:
                st.text(names[i])
                st.image(posters[i])