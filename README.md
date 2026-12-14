
# HomeValue – House Price Prediction Using Machine Learning

## Project Overview

HomeValue is a machine learning-based web application developed to predict house prices based on important property details. It helps users estimate property values using a trained Gradient Boosting Regression model.

## Abstract

The HomeValue project aims to provide an efficient and user-friendly system for predicting house prices. The application uses machine learning techniques to analyze property information and generate estimated prices.

Users can enter property details and receive predicted house prices through a simple web interface. The system also provides a dashboard with prediction statistics and a history of previous predictions.

## Key Features

- House price prediction
- Machine learning integration
- Gradient Boosting Regression model
- Interactive dashboard
- Prediction history
- Property price visualization
- User-friendly interface

## Technologies Used

**Frontend**
- HTML
- CSS
- Bootstrap
- JavaScript
- Chart.js

**Backend**
- Python
- Flask

**Machine Learning**
- Scikit-learn
- Pandas
- NumPy
- Gradient Boosting Regression

**Database**
- SQLite

## Project Structure

```text
HomeValue/
│
├── dataset/
│   └── house_prices.csv
│
├── static/
│   ├── css/
│   ├── images/
│   └── js/
│
├── templates/
│   ├── about.html
│   ├── dashboard.html
│   ├── history.html
│   ├── index.html
│   ├── predict.html
│   └── result.html
│
├── app.py
├── generate_dataset.py
├── train_model.py
├── house_price_model.pkl
├── requirements.txt
└── README.md
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/lunalubnaiqbal-code/HomeValue-House-Price-Prediction.git
```

2. Open the project folder:

```bash
cd HomeValue-House-Price-Prediction
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the application:

```bash
python app.py
```

5. Open your browser and visit:

```text
http://127.0.0.1:5000
```

## Project Objective

To develop a machine learning-based web application that provides estimated house prices and helps users understand property values through data analysis and visualization.

## Developed By

**Lubna Iqbal**

BCA Student  
Yenepoya Institute of Arts, Science, Commerce and Management

## Project Type

Academic Project – Bachelor of Computer Applications (BCA)

## Project Screenshots

### Home Page
![Home Page](static/Screenshot%202026-12-14%20182135.png)

### Prediction Page
![Prediction Page](static/Screenshot%202026-12-14%20182242.png)

### Dashboard
![Dashboard](static/Screenshot%202026-12-14%20182353.png)

### Prediction History
![Prediction History](static/Screenshot%202026-12-14%20182341.png)
