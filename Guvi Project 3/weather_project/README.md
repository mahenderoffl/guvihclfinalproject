# Weather Data Acquisition & Cleaning Project

## Overview
This project demonstrates an end-to-end weather data pipeline using Python, pandas, and Streamlit. It covers data collection from CSV files and live APIs, advanced cleaning, and interactive visualization.

## Features
- Load and merge multiple CSV datasets
- Integrate live weather data via OpenWeatherMap API
- Clean and preprocess data (missing values, duplicates, date formatting)
- Interactive Streamlit dashboard for upload, cleaning, and visualization
- Download cleaned dataset
- Trend visualization

## Setup
1. Clone this repository or copy the project folder.
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. (Optional) Add your OpenWeatherMap API key to Streamlit secrets:
   - Create a `.streamlit/secrets.toml` file:
     ```
     [OPENWEATHER_API_KEY]
     key = "your_api_key_here"
     ```

## Running the App
```
streamlit run app.py
```

## Folder Structure
- `data/` - Place your raw/sample CSV files here
- `scripts/` - Data cleaning and API integration scripts
- `app.py` - Main Streamlit dashboard

## Marking Rubric Coverage
- Problem Definition & Objectives
- Data Collection & Sources
- Data Cleaning & Preparation
- Data Exploration & Summarization
- Data Visualization
- Insights & Interpretation
- Report & Presentation

---
