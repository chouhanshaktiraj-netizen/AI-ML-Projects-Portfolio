<div align="center">

# 🎬 CineVerse AI - Movie Recommendation System

### Discover Movies You'll Love with Machine Learning

An intelligent **Movie Recommendation System** built using **Python, Flask, Scikit-learn, and the TMDB API**. The application recommends similar movies using **Content-Based Filtering** and **Cosine Similarity**, wrapped in a modern, responsive web interface.

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-black?logo=flask)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-Machine%20Learning-orange?logo=scikitlearn)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-blue?logo=pandas)
![HTML5](https://img.shields.io/badge/HTML5-Frontend-orange?logo=html5)
![CSS3](https://img.shields.io/badge/CSS3-Styling-blue?logo=css3)
![JavaScript](https://img.shields.io/badge/JavaScript-Interactive-yellow?logo=javascript)

</div>

---

# 📌 Overview

CineVerse AI is a **content-based movie recommendation system** that suggests similar movies based on their genres, keywords, cast, crew, and movie overview.

The recommendation engine is built using **Natural Language Processing (NLP)** techniques with **CountVectorizer**, **Porter Stemmer**, and **Cosine Similarity**. The frontend communicates with a Flask backend to deliver recommendations instantly along with movie posters fetched from **The Movie Database (TMDB) API**.

---

# ✨ Features

- 🎬 Content-Based Movie Recommendation Engine
- 🤖 Machine Learning Powered Recommendations
- 🔍 Movie Search with Autocomplete
- 🖼️ Live Movie Posters from TMDB API
- ⚡ Fast Recommendation Engine
- 🎨 Modern Responsive UI
- 🌐 Flask Backend
- 📱 Mobile Friendly Design
- ⭐ Movie Ratings
- 🎭 Genre Information
- 📅 Release Date
- 📝 Movie Overview
- ▶️ Watch Trailer Support (TMDB)

---

# 🧠 Machine Learning Workflow

```
Movies Dataset
        │
        ▼
Data Cleaning
        │
        ▼
Feature Engineering
        │
        ▼
Text Preprocessing
        │
        ▼
Porter Stemming
        │
        ▼
CountVectorizer
        │
        ▼
Cosine Similarity Matrix
        │
        ▼
Recommendation Engine
```

---

# 🛠️ Tech Stack

## Backend

- Python
- Flask
- Scikit-learn
- Pandas
- NumPy
- Pickle

## Machine Learning

- CountVectorizer
- Cosine Similarity
- Porter Stemmer
- NLP

## Frontend

- HTML5
- CSS3
- JavaScript

## API

- TMDB API

---

# 📂 Project Structure

```text
CineVerse-AI-Movie-Recommendation-System
│
├── app.py
├── train.py
├── recommendation.py
├── requirements.txt
├── README.md
│
├── model/
│   ├── model.pkl
│   └── similarity.pkl
│
├── data/
│   ├── movies.csv
│   └── credits.csv
│
├── templates/
│   └── index.html
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
└── .env
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/chouhanshaktiraj-netizen/CineVerse-AI-Movie-Recommendation-System.git
```

```bash
cd CineVerse-AI-Movie-Recommendation-System
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv venv
```

Activate

```bash
venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Create TMDB API Key

Create a `.env` file

```env
TMDB_API_KEY=YOUR_API_KEY
```

---

## Train Model

```bash
python train.py
```

This generates

```
model.pkl
similarity.pkl
```

inside the `model` folder.

---

## Run Application

```bash
python app.py
```

Open your browser

```
http://127.0.0.1:5000
```

---

# 📊 Dataset

Dataset used:

**TMDB 5000 Movie Dataset**

Contains approximately **4,800 movies** with metadata including:

- Genres
- Cast
- Crew
- Keywords
- Overview
- Popularity
- Ratings

---

# 📈 Recommendation Algorithm

The recommendation system uses:

- Content-Based Filtering
- NLP Text Processing
- Porter Stemming
- Count Vectorization
- Cosine Similarity

The engine compares movie feature vectors and recommends the most similar movies.

---

# 🚀 Future Improvements

- ❤️ Favorite Movies
- 🌙 Dark Mode
- 🎞️ Embedded Trailer Player
- 📈 Trending Movies
- 🔥 Popular Movies
- ⭐ Top Rated Movies
- 📱 Progressive Web App (PWA)
- ☁️ Cloud Deployment

---

# 📸 Screenshots

Add screenshots here after deployment.

Example:

```
screenshots/

c:\f\movie-details.png 
c:\f\recommendation.png 
c:\f\home.png
```

---

# 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push the branch
5. Open a Pull Request

---

# 📜 License

This project is licensed under the **MIT License**.

---

# 👨‍💻 Developer

**Shaktiraj Singh Chouhan**

Integrated M.Tech in Artificial Intelligence

VIT Bhopal University

GitHub

https://github.com/chouhanshaktiraj-netizen

---

<div align="center">

### ⭐ If you found this project useful, consider giving it a Star!

Made with ❤️ using Python, Flask, Machine Learning & TMDB API

</div>