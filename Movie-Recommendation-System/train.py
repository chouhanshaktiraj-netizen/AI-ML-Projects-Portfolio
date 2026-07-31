import ast
import pickle
import pandas as pd

from nltk.stem.porter import PorterStemmer
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

print("=" * 60)
print("Loading datasets...")
print("=" * 60)

# ---------------------------------------------------
# Load datasets
# ---------------------------------------------------

movies = pd.read_csv("data/movies.csv")
credits = pd.read_csv("data/credits.csv")

print("Movies Dataset :", movies.shape)
print("Credits Dataset:", credits.shape)

# ---------------------------------------------------
# Merge datasets
# ---------------------------------------------------

movies = movies.merge(credits, on="title")

# ---------------------------------------------------
# Select required columns
# ---------------------------------------------------

movies = movies[
    [
        "id",
        "title",
        "overview",
        "genres",
        "keywords",
        "cast",
        "crew",
    ]
]

movies.dropna(inplace=True)

print("\nAfter Cleaning:", movies.shape)


# ---------------------------------------------------
# Helper Functions
# ---------------------------------------------------

def convert(text):
    L = []

    for i in ast.literal_eval(text):
        L.append(i["name"])

    return L


def convert_cast(text):
    L = []

    counter = 0

    for i in ast.literal_eval(text):
        if counter < 3:
            L.append(i["name"])
            counter += 1
        else:
            break

    return L


def fetch_director(text):
    L = []

    for i in ast.literal_eval(text):
        if i["job"] == "Director":
            L.append(i["name"])
            break

    return L


# ---------------------------------------------------
# Feature Engineering
# ---------------------------------------------------

print("\nProcessing features...")

movies["genres"] = movies["genres"].apply(convert)
movies["keywords"] = movies["keywords"].apply(convert)
movies["cast"] = movies["cast"].apply(convert_cast)
movies["crew"] = movies["crew"].apply(fetch_director)

movies["overview"] = movies["overview"].apply(lambda x: x.split())

# Remove spaces from names

movies["genres"] = movies["genres"].apply(
    lambda x: [i.replace(" ", "") for i in x]
)

movies["keywords"] = movies["keywords"].apply(
    lambda x: [i.replace(" ", "") for i in x]
)

movies["cast"] = movies["cast"].apply(
    lambda x: [i.replace(" ", "") for i in x]
)

movies["crew"] = movies["crew"].apply(
    lambda x: [i.replace(" ", "") for i in x]
)

# Create tags

movies["tags"] = (
    movies["overview"]
    + movies["genres"]
    + movies["keywords"]
    + movies["cast"]
    + movies["crew"]
)

# ---------------------------------------------------
# Final DataFrame
# ---------------------------------------------------

new_df = movies[["id", "title", "tags"]].copy()

new_df.rename(columns={"id": "movie_id"}, inplace=True)

new_df["tags"] = new_df["tags"].apply(lambda x: " ".join(x))

new_df["tags"] = new_df["tags"].apply(lambda x: x.lower())

# ---------------------------------------------------
# Stemming
# ---------------------------------------------------

print("Applying stemming...")

ps = PorterStemmer()


def stem(text):
    y = []

    for word in text.split():
        y.append(ps.stem(word))

    return " ".join(y)


new_df["tags"] = new_df["tags"].apply(stem)

# ---------------------------------------------------
# Vectorization
# ---------------------------------------------------

print("Creating vectors...")

cv = CountVectorizer(
    max_features=5000,
    stop_words="english"
)

vectors = cv.fit_transform(new_df["tags"]).toarray()

print("Calculating cosine similarity...")

similarity = cosine_similarity(vectors)

# ---------------------------------------------------
# Save Model
# ---------------------------------------------------

print("Saving model...")

pickle.dump(
    new_df,
    open("model/model.pkl", "wb")
)

pickle.dump(
    similarity,
    open("model/similarity.pkl", "wb")
)

print("\n" + "=" * 60)
print("Movie Recommendation Model Created Successfully!")
print("=" * 60)

print(f"Total Movies      : {len(new_df)}")
print(f"Vector Shape      : {vectors.shape}")
print(f"Similarity Shape  : {similarity.shape}")

print("\nFiles Saved:")

print("model/model.pkl")
print("model/similarity.pkl")

print("=" * 60)