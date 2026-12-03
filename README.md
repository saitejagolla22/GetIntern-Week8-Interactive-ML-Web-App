# Week 8: Interactive ML Web App with Streamlit

## Project Overview
This project converts a trained Machine Learning regression model into an interactive web application using Streamlit.

Users can enter housing-related features and obtain estimated median house values.

## Technologies Used
- Python
- Scikit-learn
- Pandas
- Joblib
- Streamlit
- GitHub
- Streamlit Community Cloud

## Machine Learning Model
**Dataset:** California Housing Dataset

**Selected Model:** [Enter Linear Regression or Random Forest Regressor]

The trained model was serialized using Joblib and saved as `model.pkl`.

## Application Features
- Interactive sliders for eight housing features
- Real-time property value prediction
- Simple and user-friendly interface
- Public cloud deployment

## Project Files
- `app.py` – Streamlit application
- `model.pkl` – Serialized ML model and feature metadata
- `requirements.txt` – Python dependencies
- `Week7_Training_Notebook.ipynb` – Model training notebook

## Live Application

[Open My Real Estate Price Predictor](PASTE_YOUR_STREAMLIT_URL_HERE)

## Application Screenshot

![Streamlit Application](app_screenshot.png)

## How to Run Locally

Install dependencies:

`pip install -r requirements.txt`

Run the application:

`streamlit run app.py`

## Conclusion
This capstone demonstrates the complete process of saving a trained Machine Learning model, building an interactive web interface, and deploying it publicly using Streamlit Community Cloud.
