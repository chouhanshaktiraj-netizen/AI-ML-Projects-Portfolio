from flask import Flask, render_template, request, jsonify
import pickle
from recommendation import recommend

app = Flask(__name__)

# Load movie titles
movies = pickle.load(open("model/model.pkl", "rb"))
movie_list = movies["title"].tolist()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/recommend", methods=["POST"])
def get_recommendations():

    movie = request.form.get("movie")

    try:

        recommended_movies = recommend(movie)

        return jsonify({
            "status": "success",
            "movies": recommended_movies
        })

    except Exception as e:

        return jsonify({
            "status": "error",
            "message": str(e)
        })


@app.route("/movies")
def movies_search():

    query = request.args.get("q", "").lower()

    results = [
        movie
        for movie in movie_list
        if query in movie.lower()
    ][:10]

    return jsonify(results)


if __name__ == "__main__":
    app.run(debug=True)