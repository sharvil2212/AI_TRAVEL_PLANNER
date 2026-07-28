# ✈️ AI Travel Planner using K-Nearest Neighbors (KNN)

## 📌 Project Overview

AI Travel Planner is a web-based Machine Learning application developed using **Python**, **Flask**, and the **K-Nearest Neighbors (KNN)** algorithm.

The application recommends suitable hotels and generates a personalized travel itinerary based on the user's:

- 🌍 Destination
- 📅 Number of Days
- 👥 Number of Travellers
- 💰 Budget

The project works completely offline using custom datasets and does not require any external travel APIs.

---

# 🎯 Objectives

- Recommend hotels based on destination and budget.
- Generate a day-wise travel itinerary.
- Calculate budget allocation for the trip.
- Demonstrate the use of Machine Learning in a real-world travel planning application.
- Provide a simple and user-friendly web interface using Flask.

---

# 🤖 Machine Learning Algorithm

## K-Nearest Neighbors (KNN)

The project uses the **K-Nearest Neighbors (KNN)** algorithm to recommend hotels.

The recommendation is based on two hotel features:

- Hotel Price
- Hotel Rating

The algorithm calculates the **Euclidean Distance** between hotels and suggests the nearest matching hotels according to the user's budget.

---

# 🌐 Features

- ✈️ AI-based Travel Planning
- 🏨 Hotel Recommendation
- 🗺️ Day-wise Itinerary
- 💰 Budget Breakdown
- 👥 Traveller-based Budget Calculation
- 📍 Destination-based Recommendations
- 📊 Offline Dataset-based System
- 💻 Flask Web Interface

---

# 🛠 Technologies Used

- Python
- Flask
- HTML5
- CSS3
- Pandas
- NumPy
- Scikit-Learn
- Joblib
- LangGraph

---

# 📂 Project Structure

```
AI_TRAVEL_PLANNER
│
├── __pycache__
│
├── dataset
│   ├── attractions.csv
│   └── hotels.csv
│
├── static
│   ├── images
│   │   └── travel.png
│   └── style.css
│
├── templates
│   ├── index.html
│   └── result.html
│
├── .gitignore
├── app.py
├── graph.py
├── hotel_model.pkl
├── nodes.py
├── recommender.py
├── state.py
├── train_model.py
├── requirements.txt
└── README.md
```

---

# 📊 Dataset

## Hotels Dataset

Contains:

- Hotel Name
- City
- Price
- Rating
- Address
- Nearby Attractions

## Attractions Dataset

Contains:

- City
- Tourist Places

The datasets are stored locally in CSV format.

---

# ⚙️ Installation

Install the required Python libraries:

```bash
pip install -r requirements.txt
```

---

# ▶️ Train the Model

Run:

```bash
python train_model.py
```

This generates:

```
hotel_model.pkl
```

---

# ▶️ Run the Application

Start the Flask server:

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

# 💻 User Input

The user enters:

- 🌍 Destination
- 📅 Number of Days
- 👥 Number of Travellers
- 💰 Budget

---

# 📋 Output

The application displays:

- 🏨 Recommended Hotels
- ⭐ Hotel Ratings
- 📍 Hotel Address
- 🎯 Nearby Attractions
- 🗺️ Day-wise Travel Itinerary
- 💰 Budget Breakdown

---

# 🧠 Machine Learning Workflow

```
User Input
      │
      ▼
Destination
Days
Travellers
Budget
      │
      ▼
Hotel Dataset
      │
      ▼
Feature Selection
(Price, Rating)
      │
      ▼
KNN Algorithm
      │
      ▼
Nearest Matching Hotels
      │
      ▼
Hotel Recommendation
      │
      ▼
Travel Itinerary
      │
      ▼
Budget Breakdown
```

---

# 📈 Machine Learning Concepts Used

- K-Nearest Neighbors (KNN)
- Euclidean Distance
- Dataset-based Recommendation System
- Budget Filtering
- Destination Filtering
- Feature Selection

---

# 🚀 Future Enhancements

- Google Maps Integration
- Weather Forecast
- Online Hotel Booking
- AI Chat Assistant
- User Login System
- PDF Trip Report
- Voice-based Travel Planning

---

# 🎓 Academic Purpose

This project was developed as a **Diploma Computer Science (3rd Year)** Machine Learning mini project to demonstrate the practical implementation of Artificial Intelligence and Machine Learning concepts using Python and Flask.

---

# 📜 License

This project is developed for educational purposes only.