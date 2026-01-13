# Climate Visualization Dashboard

This project is a full-stack climate data visualization tool featuring an interactive 3D globe, country-level metric filtering, and historical climate trends over time. The frontend is built with React and react-globe.gl, while the backend is powered by Flask and connected to a MySQL database.

## Project Features

- Interactive 3D globe showing by country and year.
- Country and year selection via dropdown toolbar.
- Dynamic line charts displaying temperature, CO₂ emissions, sea level, and forest area trends.
- CRUD panel to update, add and delete climate metrics.
- Atmospheric glow and tooltip interactivity for selected countries.

## Tech Stack

Frontend:
- React.js
- react-globe.gl
- Chart.js
- CSS Modules

Backend:
- Flask (Python)
- REST API

Database:
- MySQL (normalized schema with `country`, `year_data`, and `climatemetric` tables)

## Folder Structure

```
climate-dashboard/
├── Backend/
│   ├── app.py
│   ├── requirements.txt
│   └── ... (DB connection files)
├── Frontend/
│   └── react_app/
│       ├── src/
│       │   ├── components/
│       │   ├── styles/
│       │   └── App.js
│       └── package.json
```


## Prerequisites

- Python 3.8 or later
- Node.js 18 or 20+
- MySQL 5.7 or later

## How to Run the Project

### 1. Backend Setup (Flask)

1. Navigate to the backend folder:
   cd Backend

2. Create and activate a virtual environment:
   python -m venv venv
   venv\Scripts\activate   (for Windows)

3. Install Python dependencies:
   pip install -r requirements.txt

4. Configure your database connection in `app.py`:
   mysql.connector.connect(
       host="localhost",
       user="your_username",
       password="your_password",
       database="climate_db"
   )

5. Start the Flask server:
   python app.py

The Flask backend will run at http://localhost:5000

### 2. Frontend Setup (React)

1. Navigate to the frontend folder:
   cd Frontend/react_app

2. Install dependencies:
   npm install

3. Start the React development server:
   npm start

React will run at http://localhost:3000 and fetch data from the Flask backend.

## API Endpoints

Method | Route | Description
-------|-------|-------------
GET | /temperature | Returns all globe point data
GET | /hover-data?country=XX&year=YYYY | Returns climate metrics for a country-year pair
POST | /update-data | Add or update metrics in the database

## Notes

- Ensure the MySQL database is running and pre-populated with country and year records.
- Backend and frontend must be run concurrently for the application to work end-to-end.
- CORS is enabled in Flask to support requests from the React frontend.

## Authors

**Kishore Kumar Ramkumar**  
Master's in Data Science, Indiana University  
Email: [kramkum@iu.edu](mailto:kramkum@iu.edu)

**Mohammed Fahad Shahul Hameed**  
Master's in Data Science, Indiana University  
Email: [moshahul@iu.edu](mailto:moshahul@iu.edu)

**Charulatha Sanisetty**  
Master's in Computer Science, Indiana University  
Email: [chsanise@iu.edu](mailto:chsanise@iu.edu)

