from flask import Flask
import os
import psycopg2

app = Flask(__name__)

# Function to connect to the PostgreSQL database
def get_db_connection():
    conn = psycopg2.connect(
        host=os.getenv('DB_HOST', 'db'),       # Database host (from environment variable or default 'db')
        database=os.getenv('DB_NAME', 'flaskdb'), # Database name
        user=os.getenv('DB_USER', 'flaskuser'),   # Database username
        password=os.getenv('DB_PASSWORD', 'flaskpass') # Database password
    )
    return conn

@app.route('/')
def home():
    # Connect to database and run a simple query to get current time
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('SELECT NOW();')  # Execute SQL query to get current time
    db_time = cur.fetchone()[0]   # Fetch the result
    cur.close()
    conn.close()
    return f"<h1>Flask App is Running!</h1><p>Database Time: {db_time}</p>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)  # Run Flask app on port 5000
