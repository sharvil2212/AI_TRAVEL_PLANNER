# ✈️ AI Travel Planner using K-Nearest Neighbors (KNN)

## 📌 Project Overview

AI Travel Planner is a Machine Learning-based web application that helps users plan their trips intelligently. The application recommends hotels, generates personalized day-wise travel itineraries, and provides budget planning based on the user's destination, trip duration, budget, and number of travellers.

The project uses the K-Nearest Neighbors (KNN) algorithm for hotel recommendations and provides a user-friendly web interface developed using Flask.

---

## ✨ Features

- 🏠 Attractive Home Page
- 🤖 AI-Powered Travel Recommendations
- 🏨 Smart Hotel Recommendation
- 🗓️ Personalized Day-wise Itinerary
- 💰 Intelligent Budget Planning
- 📍 Destination-Based Recommendations
- ⚡ Fast and User-Friendly Interface
- 📊 Dataset-Based Machine Learning

---

## 🤖 Machine Learning Algorithm

### K-Nearest Neighbors (KNN)

The KNN algorithm recommends hotels by comparing:

- Hotel Price
- Hotel Rating

The nearest hotels are selected using Euclidean Distance.

---

## 🛠️ Technologies Used

- Python
- Flask
- HTML5
- CSS3
- Pandas
- NumPy
- Scikit-learn
- Joblib
- LangGraph

---

## 📂 Project Structure

```text
AI_TRAVEL_PLANNER
│
├── dataset
│   ├── hotels.csv
│   └── attractions.csv
│
├── static
│   ├── style.css
│   └── image
│       └── travel.png
│
├── templates
│   ├── home.html
│   ├── index.html
│   ├── result.html
│   └── about.html
├── app.py
├── graph.py
├── nodes.py
├── recommender.py
├── state.py
├── train_model.py
├── hotel_model.pkl
├── requirements.txt
└── README.md
```

---

## 🏠 Home Page

The application starts with an attractive landing page that introduces the AI Travel Planner.

It highlights:

- ✈️ AI Travel Planner
- 🤖 AI-Powered Recommendations
- 🏨 Smart Hotel Selection
- 🗓️ Personalized Day-wise Itinerary
- 💰 Intelligent Budget Management

Users can click the **Start Planning** button to open the travel planning form.

---

## 🧳 Travel Planning Form

Users enter:

- 🌍 Destination
- 📅 Number of Days
- 👥 Number of Travellers
- 💰 Budget (₹)

---

## 📊 Dataset

### Hotels Dataset

Contains:

- Hotel Name
- City
- Price
- Rating
- Address
- Nearby Tourist Attractions

### Attractions Dataset

Contains:

- City
- Tourist Places

---

## ⚙️ Installation

Install the required libraries.

```bash
pip install -r requirements.txt
```

---

## ▶️ Train the Model

```bash
python train_model.py
```

This generates:

```text
hotel_model.pkl
```

---

## ▶️ Run the Project

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

---

## 🖥️ Application Workflow

```text
Home Page
      │
      ▼
Travel Planner Form
      │
      ▼
User Input
      │
      ▼
KNN Model
      │
      ▼
Hotel Recommendation
      │
      ▼
Day-wise Itinerary
      │
      ▼
Budget Breakdown
```

---

## 📋 Sample Input

```text
Destination : Goa
Days        : 3
Travellers  : 2
Budget      : ₹15000
```

---

## 📋 Sample Output

```text
🏨 Recommended Hotels

Hotel Sea View ⭐⭐⭐⭐

₹2500 per night

--------------------------------

🗓️ Day-wise Itinerary

Day 1
• Visit Baga Beach
• Explore Fort Aguada

Day 2
• Visit Anjuna Beach
• Enjoy Water Sports

Day 3
• Visit Basilica of Bom Jesus
• Shopping at Panjim Market

--------------------------------

💰 Budget Breakdown

Hotel       : ₹7500
Food        : ₹3750
Transport   : ₹2250
Shopping    : ₹1000
Emergency   : ₹500
```

---

## 📈 Machine Learning Workflow

```text
User Input
      │
      ▼
Dataset
      │
      ▼
Feature Selection
(Price & Rating)
      │
      ▼
K-Nearest Neighbors (KNN)
      │
      ▼
Nearest Hotels
      │
      ▼
Recommendation
```

---

## 📚 Technical References

- Python Official Documentation
- Flask Official Documentation
- Scikit-learn Documentation
- Pandas Documentation

---

## 📜 License

This project is developed for educational purposes as a Diploma Computer Science final-year project.