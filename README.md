```
# 🚀 Flask + PostgreSQL (Dockerized App)

This project is a **Dockerized Flask web application** connected to a **PostgreSQL database**, designed as a DevOps sample project.  
It demonstrates how to use **Docker Compose** to run multi-container applications (App + Database) with proper environment variable management.

---

## 📌 Features
- Flask web application containerized with Docker.
- PostgreSQL database running in a separate container.
- Secure environment variable management using `.env`.
- Database connectivity through Docker internal networking.
- Persistent PostgreSQL data using Docker volumes.

---

## 🛠 Technologies Used
- **Flask (Python)** – Web framework.
- **PostgreSQL** – Relational database.
- **Docker & Docker Compose** – Containerization and orchestration.
- **Python psycopg2** – PostgreSQL database connector.
- **.env files** – Secure credential management.

---


```

## 📂 Project Structure

flask-docker-app/
 │
 ├── app/
 │   └── app.py              # Flask application code
 ├── Dockerfile              # Docker image definition for Flask
 ├── docker-compose.yml      # Docker Compose configuration
 ├── requirements.txt        # Python dependencies
 ├── .env                    # Environment variables (excluded from GitHub)
 └── README.md               # Project documentation

### Start the containers:

```
docker compose up -d


Access the app in your browser:

http://localhost:5000
```