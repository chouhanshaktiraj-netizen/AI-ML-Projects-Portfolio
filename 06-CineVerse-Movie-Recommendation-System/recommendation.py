import os
import pickle
import requests
from dotenv import load_dotenv

load_dotenv()

movies = pickle.load(open("model/model.pkl", "rb"))
similarity = pickle.load(open("model/similarity.pkl", "rb"))

API_KEY = os.getenv("TMDB_API_KEY")


def fetch_movie_details(movie_id):
    """
    Fetch complete movie information from TMDB
    """

    url = f"https://api.themoviedb.org/3/movie/{movie_id}"

    params = {
        "api_key": API_KEY,
        "language": "en-US"
    }

    try:

        response = requests.get(url, params=params, timeout=10)

        response.raise_for_status()

        data = response.json()

        poster = "https://image.tmdb.org/t/p/w500" + data["poster_path"] \
            if data.get("poster_path") else \
            "https://via.placeholder.com/500x750?text=No+Poster"

        return {

            "title": data.get("title"),

            "poster": poster,

            "rating": round(data.get("vote_average", 0), 1),

            "overview": data.get("overview", "Overview unavailable."),

            "release_date": data.get("release_date", "Unknown"),

            "runtime": data.get("runtime", 0),

            "genres": ", ".join(
                [g["name"] for g in data.get("genres", [])]
            ),

            "tmdb_id": data.get("id"),

            "trailer": fetch_trailer(data.get("id"))



        }

    except Exception as e:

        print(e)

        return None

def fetch_trailer(movie_id):

    url = f"https://api.themoviedb.org/3/movie/{movie_id}/videos"

    params = {
        "api_key": API_KEY,
        "language": "en-US"
    }

    try:

        response = requests.get(url, params=params, timeout=10)

        response.raise_for_status()

        data = response.json()

        for video in data.get("results", []):

            if (
                video["site"] == "YouTube"
                and video["type"] == "Trailer"
            ):
                return f"https://www.youtube.com/watch?v={video['key']}"

    except Exception as e:
        print(e)

    return None

def recommend(movie):

    movie = movie.strip()

    index = movies[movies["title"] == movie].index[0]

    distances = similarity[index]

    movie_list = sorted(

        list(enumerate(distances)),

        reverse=True,

        key=lambda x: x[1]

    )[1:11]

    recommendations = []

    for i in movie_list:

        movie_id = movies.iloc[i[0]].movie_id

        info = fetch_movie_details(movie_id)

        if info:

            recommendations.append(info)

    return recommendations
