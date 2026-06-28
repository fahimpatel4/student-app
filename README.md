cat > README.md << 'EOF'
# Student App

A Student Records web app built with Python Flask and PostgreSQL, containerized with Docker.

## Tech Stack
- Python Flask
- PostgreSQL (Docker container)
- Docker
- psycopg2

## How to Run

Step 1 - Start PostgreSQL container
docker run --name mydb -e POSTGRES_PASSWORD=admin123 -p 5432:5432 -d postgres

Step 2 - Connect to PostgreSQL and create database
docker exec -it mydb psql -U postgres
CREATE DATABASE studentdb;
\c studentdb
CREATE TABLE students (id SERIAL PRIMARY KEY, name VARCHAR(100), marks INT, grade VARCHAR(5));
INSERT INTO students (name, marks, grade) VALUES ('Fahim', 95, 'A'), ('Rahul', 78, 'B');
\q

Step 3 - Build Docker image
docker build -t student-app .

Step 4 - Run the app
docker run -p 5001:5001 student-app

Step 5 - Open browser
http://localhost:5001
EOF
