 ## Overview
 This project demonstrates an **ETL (Extract, Transform, Load)** pipeline that fetches, processes, and visualizes weather forecast data for Addis Ababa using Python. 

 ## Features
 - **Extract**: Fetches 5-day weather forecast data (40 data points, every 3 hours) from the OpenWeatherMap API.
 - **Transform**: Converts temperatures from Kelvin to Celsius, selects key fields (date, temperature, humidity, weather description), and adds an extraction timestamp.
 - **Load**: Stores the transformed data in a SQLite database (`weather_data.db`) in a `weather` table.
 - **Visualize**: Creates a scatter plot of temperatures with a gradient color scheme (red for warmer, blue for cooler) using Seaborn, with annotations for daily temperatures and simplified date labels (e.g., "Sep 2").

 ## Requirements
 - Python 3.x
 - Libraries: `requests`, `pandas`, `sqlite3`, `seaborn`, `matplotlib`
 - OpenWeatherMap API key (free tier, sign up at [openweathermap.org](https://openweathermap.org/api))

 ## Setup Instructions
 1. **Install Python**: Ensure Python 3 is installed (`python --version`).
 2. **Install Libraries**: Run `pip install requests pandas seaborn matplotlib`.
 3. **Get API Key**: Sign up at [openweathermap.org](https://openweathermap.org/api) and copy your API key.
 4. **Update API Key**: Replace `"your_openweathermap_api_key_here"` in `weather_etl.py` with your API key.
 5. **Run the Script**: Navigate to the project folder and run `python weather_etl.py`.

 ## Output
 - **Database**: A `weather_data.db` file containing the `weather` table with 40 forecast records.
 - **Visualization**: A `temperature_scatter_gradient.png` file showing a scatter plot of temperatures over 5 days.
 - **Console Output**: Log messages and a sample of the database data.

 ## Files
 - `weather_etl.py`: The main ETL pipeline script.
 - `weather_data.db`: SQLite database storing weather data.
 - `temperature_scatter_gradient.png`: The generated scatter plot.

## Example Visualization
 The scatter plot shows 40 temperature data points (5 days, every 3 hours) with:
 - Consistent-sized points colored from blue (cooler) to red (warmer).
 - Exactly 10 annotations (1 maximum and 1 minimum per day, e.g., "Max: 14.53°C @ 15:00", "Min: 13.80°C @ 18:00").
 - Simple date labels (e.g., "Sep 2" to "Sep 6").

 ## Skills Demonstrated
 - **ETL Pipeline**: Extracting data from an API, transforming it, and loading it into a database.
 - **Data Visualization**: Creating clear, attractive plots with Seaborn.
 - **Error Handling**: Using logging to track progress and catch errors.
 - **Python Programming**: Working with APIs, pandas, SQLite, and visualization libraries.

 ## Notes
 - The OpenWeatherMap free tier allows 1,000 API calls/day, sufficient for this project.
 - The database appends new data each run (check for duplicates if re-running).
 - The visualization is saved in high resolution (300 DPI) for portfolio use.