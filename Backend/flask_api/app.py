from flask import Flask, jsonify, request
from flask_cors import CORS
import mysql.connector

app = Flask(__name__)
CORS(app)

def get_connection():
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='root',
        database='climate_dashboard'
    )

@app.route('/temperature', methods=['GET'])
def get_temperature():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    query = '''
        SELECT y.year, c.country_name AS country, c.latitude AS lat, c.longitude AS lon,
               m.average_temperature AS temperature, m.co2_emissions AS co2
        FROM climatemetric m
        JOIN country c ON m.country_id = c.country_id
        JOIN year_data y ON m.year_id = y.year_id
    '''
    cursor.execute(query)
    result = cursor.fetchall()
    cursor.close()
    connection.close()
    return jsonify(result)

@app.route('/update-data', methods=['POST'])
def update_data():
    data = request.get_json()
    
    # Accept both camelCase and snake_case keys
    country = data.get('country')
    year = data.get('year')
    temperature = data.get('temperature')
    co2 = data.get('co2')
    sea_level = data.get('sea_level') or data.get('seaLevel')
    forest_area = data.get('forest_area') or data.get('forestArea')

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT country_id FROM country WHERE country_name = %s", (country,))
    country_row = cursor.fetchone()
    if not country_row:
        return jsonify({"success": False, "message": "Country not found"}), 400
    country_id = country_row[0]

    cursor.execute("SELECT year_id FROM year_data WHERE year = %s", (year,))
    year_row = cursor.fetchone()
    if not year_row:
        cursor.execute("INSERT INTO year_data (year) VALUES (%s)", (year,))
        connection.commit()
        cursor.execute("SELECT year_id FROM year_data WHERE year = %s", (year,))
        year_row = cursor.fetchone()
    year_id = year_row[0]

    cursor.execute("SELECT * FROM climatemetric WHERE country_id = %s AND year_id = %s", (country_id, year_id))
    exists = cursor.fetchone()

    if exists:
        cursor.execute('''
            UPDATE climatemetric
            SET average_temperature = %s,
                co2_emissions = %s,
                sea_level = %s,
                forest_area = %s
            WHERE country_id = %s AND year_id = %s
        ''', (temperature, co2, sea_level, forest_area, country_id, year_id))
    else:
        cursor.execute('''
            INSERT INTO climatemetric (country_id, year_id, average_temperature, co2_emissions, sea_level, forest_area)
            VALUES (%s, %s, %s, %s, %s, %s)
        ''', (country_id, year_id, temperature, co2, sea_level, forest_area))

    connection.commit()
    cursor.close()
    connection.close()

    return jsonify({"success": True}), 200

@app.route('/delete-data', methods=['DELETE'])
def delete_data():
    country = request.args.get('country')
    year = request.args.get('year')

    if not country or not year:
        return jsonify({"success": False, "message": "Missing country or year"}), 400

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT country_id FROM country WHERE country_name = %s", (country,))
    country_row = cursor.fetchone()
    if not country_row:
        return jsonify({"success": False, "message": "Country not found"}), 404
    country_id = country_row[0]

    cursor.execute("SELECT year_id FROM year_data WHERE year = %s", (year,))
    year_row = cursor.fetchone()
    if not year_row:
        return jsonify({"success": False, "message": "Year not found"}), 404
    year_id = year_row[0]

    cursor.execute("DELETE FROM climatemetric WHERE country_id = %s AND year_id = %s", (country_id, year_id))
    deleted_rows = cursor.rowcount
    connection.commit()

    cursor.close()
    connection.close()

    if deleted_rows == 0:
        return jsonify({"success": False, "message": "No matching record found to delete"}), 404

    return jsonify({"success": True, "message": "Record deleted"}), 200

@app.route('/hover-data', methods=['GET'])
def hover_data():
    country_name = request.args.get('country')
    selected_year = int(request.args.get('year'))

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    query = '''
        SELECT y.year,
               AVG(m.average_temperature) AS average_temperature,
               AVG(m.co2_emissions) AS co2_emissions,
               AVG(m.sea_level) AS sea_level,
               AVG(m.forest_area) AS forest_area,
               AVG(m.population) AS population
        FROM climatemetric m
        JOIN country c ON m.country_id = c.country_id
        JOIN year_data y ON m.year_id = y.year_id
        WHERE c.country_name = %s AND y.year <= %s
        GROUP BY y.year
        ORDER BY y.year DESC
        LIMIT 10;
    '''
    cursor.execute(query, (country_name, selected_year))
    result = cursor.fetchall()
    cursor.close()
    connection.close()
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True, host="localhost", port=5000)
