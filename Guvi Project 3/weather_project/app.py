

import streamlit as st
import pandas as pd
import plotly.express as px
from scripts.data_cleaning import load_csv_files, merge_and_clean_data
from scripts.api_integration import fetch_openweathermap

st.markdown("""
    <style>
    .main {
        background-color: #f5f7fa;
    }
    .stButton>button {
        color: white;
        background: #0072C6;
        border-radius: 8px;
        padding: 0.5em 1.5em;
        font-weight: bold;
    }
    .stSidebar {
        background-color: #e3e8ef;
    }
    .stDataFrame, .stTable {
        background: #fff;
        border-radius: 8px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.05);
    }
    /* Responsive adjustments */
    @media (max-width: 900px) {
        .main, .stApp {
            padding: 0.5em !important;
        }
        .stSidebar {
            min-width: 120px !important;
            max-width: 180px !important;
        }
        h1, h2, h3 {
            font-size: 1.2em !important;
        }
        .stButton>button {
            padding: 0.4em 1em;
            font-size: 1em;
        }
    }
    @media (max-width: 600px) {
        .main, .stApp {
            padding: 0.2em !important;
        }
        .stSidebar {
            min-width: 80px !important;
            max-width: 120px !important;
        }
        h1, h2, h3 {
            font-size: 1em !important;
        }
        .stButton>button {
            padding: 0.3em 0.7em;
            font-size: 0.95em;
        }
    }
    </style>
""", unsafe_allow_html=True)

st.set_page_config(page_title="Weather Data Dashboard", layout="wide")

# Sidebar navigation
st.sidebar.header("Navigation & Filters")
page = st.sidebar.radio("Go to", ["Dashboard", "About Project"], index=0)

if page == "About Project":
    st.markdown("""
        <div style='padding:2em 2em 2em 2em; background: linear-gradient(135deg, #e3e8ef 0%, #f5f7fa 100%); border-radius: 16px; box-shadow: 0 4px 24px rgba(0,0,0,0.07); max-width: 800px; margin: 2em auto;'>
            <h1 style='color:#0072C6; text-align:center; font-size:2.5em; margin-bottom:0.5em;'>Weather Data Acquisition & Cleaning</h1>
            <h3 style='color:#22223b; text-align:center; margin-bottom:1.5em;'>A Real-Time Weather Analytics Dashboard</h3>
            <p style='font-size:1.2em; color:#333; line-height:1.7;'>
                This project is a modern, interactive dashboard for collecting, cleaning, and analyzing weather data from multiple sources.<br><br>
                <b>Key Features:</b>
                <ul style='font-size:1.1em; margin-left:1.5em;'>
                    <li>Upload and merge multiple CSV weather datasets</li>
                    <li>Fetch live weather data for <b>any city, country, or place</b> using the OpenWeatherMap API</li>
                    <li>Automatic data cleaning, validation, and outlier handling</li>
                    <li>Interactive visualizations: line, bar, scatter, and map charts</li>
                    <li>Download cleaned and merged datasets</li>
                    <li>Instant insights and summary statistics</li>
                </ul>
                <br>
                <b>How does live data work?</b><br>
                Just enter any city, country, or place in the input box and click <b>Fetch Live Data</b>. The dashboard will call a real-time weather API and instantly add the latest weather for that location to your analysis and visualizations.<br><br>
                <b>Why is this project special?</b><br>
                It combines data engineering, analytics, and a beautiful user experience. The dashboard is designed for both technical and non-technical users, making weather data exploration easy and powerful.<br>
            </p>
            <div style='margin-top:2em; text-align:center; color:#888; font-size:1em;'>
                Developed by <b>Mahender Banoth</b> (IIT Patna)
            </div>
        </div>
    """, unsafe_allow_html=True)

else:
    st.title("Weather Data Acquisition & Cleaning")
    uploaded_files = st.sidebar.file_uploader("Upload CSV files", accept_multiple_files=True)
    dfs = []
    if uploaded_files:
        dfs = [pd.read_csv(f) for f in uploaded_files]

    # Option to load sample data
    if st.sidebar.button("Load Sample Data"):
        import os
        sample_dir = os.path.join(os.path.dirname(__file__), 'data')
        sample_files = [os.path.join(sample_dir, f) for f in os.listdir(sample_dir) if f.endswith('.csv')]
        dfs = [pd.read_csv(f) for f in sample_files]

    # API Data Collection
    city = st.sidebar.text_input("Enter city for live weather data")
    api_key = st.secrets["OPENWEATHER_API_KEY"] if "OPENWEATHER_API_KEY" in st.secrets else ""
    if st.sidebar.button("Fetch Live Data") and city and api_key:
        live_data = fetch_openweathermap(city, api_key)
        dfs.append(pd.DataFrame([live_data]))

    if dfs:
        df_clean = merge_and_clean_data(dfs)
        # Convert Date to datetime if not already
        df_clean["Date"] = pd.to_datetime(df_clean["Date"], errors="coerce")
        # Add latitude and longitude if missing, using a city-to-coordinates dictionary
        city_coords = {
            "Chennai": (13.0827, 80.2707),
            "Delhi": (28.6139, 77.2090),
            "Mumbai": (19.0760, 72.8777),
            "Bangalore": (12.9716, 77.5946),
            "Hyderabad": (17.3850, 78.4867),
            "Kolkata": (22.5726, 88.3639),
            "Pune": (18.5204, 73.8567),
            "Ahmedabad": (23.0225, 72.5714)
        }
        if "Latitude" not in df_clean.columns or "Longitude" not in df_clean.columns:
            df_clean["Latitude"] = df_clean["City"].map(lambda c: city_coords.get(c, (None, None))[0])
            df_clean["Longitude"] = df_clean["City"].map(lambda c: city_coords.get(c, (None, None))[1])
        # Sidebar filters
        cities = df_clean["City"].dropna().unique().tolist()
        selected_cities = st.sidebar.multiselect("Filter by City", options=cities, default=cities)
        min_date = df_clean["Date"].min()
        max_date = df_clean["Date"].max()
        date_range = st.sidebar.date_input("Date Range", [min_date, max_date], min_value=min_date, max_value=max_date)
        # Weather condition filter (if available)
        # Example: st.sidebar.selectbox("Weather Condition", ...)

        # Apply filters
        filtered_df = df_clean[df_clean["City"].isin(selected_cities)]
        if len(date_range) == 2:
            filtered_df = filtered_df[(filtered_df["Date"] >= pd.to_datetime(date_range[0])) & (filtered_df["Date"] <= pd.to_datetime(date_range[1]))]

        st.write("Filtered & Cleaned Data", filtered_df)
        st.download_button("Download Cleaned CSV", filtered_df.to_csv(index=False), "cleaned_weather.csv")

        # Visualization Tabs
        tab1, tab2, tab3 = st.tabs(["Line/Bar Charts", "Scatter Plot", "Map"])

        with tab1:
            st.subheader("Temperature Trend (Line & Bar)")
            if not filtered_df.empty:
                fig_line = px.line(filtered_df, x="Date", y="Temp", color="City", markers=True, title="Temperature Over Time")
                st.plotly_chart(fig_line, use_container_width=True)
                fig_bar = px.bar(filtered_df, x="Date", y="Temp", color="City", barmode="group", title="Temperature Bar Chart")
                st.plotly_chart(fig_bar, use_container_width=True)
            else:
                st.info("No data to display.")

        with tab2:
            st.subheader("Temperature vs. Humidity (Scatter Plot)")
            if "Humidity" in filtered_df.columns and not filtered_df["Humidity"].isnull().all():
                fig_scatter = px.scatter(filtered_df, x="Temp", y="Humidity", color="City", hover_data=["Date"], title="Temp vs. Humidity")
                st.plotly_chart(fig_scatter, use_container_width=True)
            else:
                st.info("No humidity data available.")

        with tab3:
            st.subheader("Geographical Map (City Locations)")
            # If you have latitude/longitude columns, use them. Otherwise, show city names.
            if "Latitude" in filtered_df.columns and "Longitude" in filtered_df.columns:
                fig_map = px.scatter_mapbox(
                    filtered_df,
                    lat="Latitude",
                    lon="Longitude",
                    color="City",
                    hover_name="City",
                    hover_data=["Temp", "Humidity", "Date"],
                    zoom=3,
                    height=400,
                )
                fig_map.update_layout(mapbox_style="open-street-map")
                st.plotly_chart(fig_map, use_container_width=True)
            else:
                st.info("No latitude/longitude data available for mapping. Add these columns for map visualization.")
    else:
        st.info("Please upload data, load sample data, or fetch live data to begin.")
