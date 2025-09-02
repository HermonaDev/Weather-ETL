import requests  # For making API calls to fetch weather data
import pandas as pd  # For organizing and transforming data
import sqlite3  # For storing data in a database
import seaborn as sns  # For creating pretty visualizations
import matplotlib.pyplot as plt  # For plotting the chart
from datetime import datetime  # For adding timestamps
import logging  # For logging progress and errors

# Set up logging to show progress and catch errors in a clear format
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# Configuration settings for the project
API_KEY = "190ddc746c18271cf891114de253fa9e"  # Your OpenWeatherMap API key
CITY = "Addis Ababa"  # City to fetch weather data for
BASE_URL = f"http://api.openweathermap.org/data/2.5/forecast?q={CITY}&appid={API_KEY}"  # API URL

def extract_data():
    """Extract weather data from OpenWeatherMap API.
    Returns a JSON object with 5-day forecast data or None if there's an error."""
    try:
        response = requests.get(BASE_URL)
        response.raise_for_status()
        logging.info("Successfully extracted data from API")
        return response.json()
    except requests.exceptions.RequestException as e:
        logging.error(f"Error extracting data: {e}")
        return None

def transform_data(raw_data):
    """Transform raw weather data into a clean format.
    Converts temperature to Celsius, selects key fields, and returns a DataFrame."""
    if not raw_data or 'list' not in raw_data:
        logging.error("No valid data to transform")
        return None

    weather_list = raw_data['list']
    transformed_data = []

    for entry in weather_list:
        temp_celsius = entry['main']['temp'] - 273.15
        data = {
            'date': entry['dt_txt'],
            'temperature_celsius': round(temp_celsius, 2),
            'humidity': entry['main']['humidity'],
            'weather_description': entry['weather'][0]['description'],
            'extracted_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        transformed_data.append(data)

    df = pd.DataFrame(transformed_data)
    logging.info("Data transformed successfully")
    return df

def load_data(df):
    """Load transformed data into a SQLite database.
    Saves data to 'weather' table and prints a sample to verify."""
    if df is None or df.empty:
        logging.error("No data to load into database")
        return

    try:
        conn = sqlite3.connect('weather_data.db')
        df.to_sql('weather', conn, if_exists='append', index=False)
        conn.commit()
        logging.info("Data loaded into SQLite database")

        query = "SELECT * FROM weather LIMIT 2"
        result = pd.read_sql(query, conn)
        print("Sample data from database (first 2 rows):")
        print(result)
        conn.close()
    except sqlite3.Error as e:
        logging.error(f"Error loading data into database: {e}")

def visualize_data(df):
    """Create a scatter plot with gradient-colored points for temperature.
    Annotates exactly one daily minimum and one maximum temperature with time."""
    if df is None or df.empty:
        logging.error("No data to visualize")
        return

    try:
        sns.set_style("whitegrid")  # Set Seaborn style for a clean look
        df['date'] = pd.to_datetime(df['date'])  # Convert dates to datetime format
        df['day'] = df['date'].dt.date  # Extract date for grouping by day

        # Find max and min temperatures for each day
        max_temps = df.groupby('day')['temperature_celsius'].idxmax()
        min_temps = df.groupby('day')['temperature_celsius'].idxmin()

        plt.figure(figsize=(12, 6))  # Create a figure with size 12x6 inches
        # Plot scatter points with consistent size and gradient color
        sns.scatterplot(data=df, x='date', y='temperature_celsius', hue='temperature_celsius',
                    palette='coolwarm', s=100, legend=False)  # Fixed size s=100

        # Add annotations for max and min temperatures, one per type per day
        annotated_max_days = set()  # Track days with max annotations
        annotated_min_days = set()  # Track days with min annotations
        for idx in max_temps:
            row = df.loc[idx]
            day = row['day']
            if day not in annotated_max_days:  # Ensure only one max per day
                time_str = row['date'].strftime('%H:%M')
                plt.text(row['date'], row['temperature_celsius'] + 0.5,
                        f"Max: {row['temperature_celsius']}°C @{time_str}",
                        ha='center', fontsize=9, color='#00695C',
                        bbox=dict(facecolor='white', alpha=0.8))
                annotated_max_days.add(day)
        for idx in min_temps:
            row = df.loc[idx]
            day = row['day']
            if day not in annotated_min_days:  # Ensure only one min per day
                time_str = row['date'].strftime('%H:%M')
                plt.text(row['date'], row['temperature_celsius'] + 0.5,
                        f"Min: {row['temperature_celsius']}°C @{time_str}",
                        ha='center', fontsize=9, color='#00695C',
                        bbox=dict(facecolor='white', alpha=0.8))
                annotated_min_days.add(day)

        # Customize plot for clarity and appeal
        plt.title(f'5-Day Temperature Forecast for {CITY}', fontsize=16, pad=20, weight='bold')
        plt.xlabel('Date', fontsize=12)
        plt.ylabel('Temperature (°C)', fontsize=12)
        # Simplify x-axis to show day and month
        plt.xticks(ticks=df['date'][::8],
                labels=df['date'][::8].dt.strftime('%b %d'),
                rotation=0, fontsize=10)
        plt.yticks(fontsize=10)
        plt.grid(True, linestyle='--', alpha=0.7)
        plt.tight_layout()
        # Save the plot in high resolution
        plt.savefig('temperature_scatter_gradient.png', dpi=300)
        logging.info("Temperature scatter chart saved as 'temperature_scatter_gradient.png'")
        plt.show()
    except Exception as e:
        logging.error(f"Error creating visualization: {e}")

if __name__ == "__main__":
    # Run the ETL pipeline and visualization
    raw_data = extract_data()
    transformed_data = transform_data(raw_data)
    load_data(transformed_data)
    visualize_data(transformed_data)