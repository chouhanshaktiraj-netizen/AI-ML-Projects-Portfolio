# 🌸 Iris Flower Classifier AI

A modern Machine Learning web application that predicts the species of an Iris flower using a trained **Random Forest Classifier**. The model is deployed with **Flask**, features a responsive frontend built with **HTML, CSS, and JavaScript**, and is containerized using **Docker**.

---

## 📌 Overview

This project demonstrates a complete Machine Learning deployment workflow:

- Data preprocessing and model training
- Random Forest classification using Scikit-Learn
- Model serialization with Joblib
- Flask REST API
- Interactive web interface
- Docker containerization

Users can enter the four Iris flower measurements and instantly receive:

- 🌸 Predicted flower species
- 📊 Prediction confidence
- 📈 Probability distribution for all classes
- 🖼️ Dynamic flower image

---

## ✨ Features

- 🌿 Random Forest Machine Learning model
- 🚀 Flask REST API
- 🎨 Modern responsive UI
- 🌙 Glassmorphism design
- 📊 Animated confidence & probability bars
- 🖼️ Dynamic flower images
- ⚡ Fast predictions
- 🐳 Docker support
- 📱 Mobile responsive

---

# 🛠️ Tech Stack

| Category | Technology |
|----------|------------|
| Programming | Python |
| Machine Learning | Scikit-Learn |
| Backend | Flask |
| Frontend | HTML5, CSS3, JavaScript |
| Model Storage | Joblib |
| Containerization | Docker |
| Version Control | Git & GitHub |

---

# 📂 Project Structure

```
iris-flower-classifier-ai/
│
├── assets/
│   ├── home.png
│   └── prediction.png
│
├── static/
│   ├── css/
│   ├── images/
│   └── js/
│
├── templates/
│   └── index.html
│
├── app.py
├── train.py
├── iris_model.pkl
├── requirements.txt
├── Dockerfile
├── .gitignore
└── README.md
```

---

# 🌼 Iris Flower Classes

The model predicts one of the following species:

- 🌸 Setosa
- 🌼 Versicolor
- 🌺 Virginica

---

# ⚙️ Installation

## 1. Clone Repository

```bash
git clone https://github.com/chouhanshaktiraj-netizen/iris-flower-classifier-ai.git

cd iris-flower-classifier-ai
```

---

## 2. Create Virtual Environment

Windows

```bash
python -m venv venv
```

Activate

```bash
venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Train the Model

```bash
python train.py
```

This generates

```
iris_model.pkl
```

---

## 5. Run the Application

```bash
python app.py
```

Open your browser:

```
http://127.0.0.1:5000
```

---

# 🐳 Run with Docker

Build Docker Image

```bash
docker build -t iris-api .
```

Run Container

```bash
docker run -p 5000:5000 iris-api
```

Open

```
http://localhost:5000
```

---

# 📊 Model Information

Algorithm:

- Random Forest Classifier

Input Features:

- Sepal Length
- Sepal Width
- Petal Length
- Petal Width

Output:

- Setosa
- Versicolor
- Virginica

The application also displays:

- Prediction confidence
- Class probabilities
- Representative flower image

---

# 📷 Application Preview

## Home Page

![Home](assets/home.png)


## Prediction Page


![Prediction](assets/prediction.png)

# 🚀 Future Improvements

- User authentication
- Prediction history
- Multiple ML model comparison
- Model accuracy dashboard
- Cloud deployment
- CI/CD pipeline
- Dark/Light mode

---

# 📖 Learning Objectives

This project demonstrates:

- Machine Learning model training
- Flask web development
- REST API development
- Frontend integration
- Docker containerization
- Git & GitHub workflow
- Deployment-ready project structure

---

# 👨‍💻 Author

**Shaktiraj Singh**

Integrated M.Tech in Artificial Intelligence

VIT Bhopal University

GitHub:
https://github.com/chouhanshaktiraj-netizen

---

# ⭐ If you like this project

Give it a ⭐ on GitHub!
