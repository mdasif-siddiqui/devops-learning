# Day 14 - Multi-Container Web Application

## Project Overview

A containerized web application using Nginx,
Flask, Gunicorn and PostgreSQL.

## Technologies

- Docker
- Docker Compose
- Nginx
- Python Flask
- Gunicorn
- PostgreSQL

## Architecture

Nginx forwards HTTP requests to Flask.
Flask communicates with PostgreSQL.
PostgreSQL stores data in a named volume.

## Startup

cd nginx-flask-postgres
cp .env.example .env

Configure local database credentials.

docker compose up -d --build --wait

## Endpoints

- http://localhost:8094/
- http://localhost:8094/health
- http://localhost:8094/db

## Troubleshooting

### Incident 1 - Backend failure

Symptom:
Root cause:
Investigation:
Resolution:
Verification:

### Incident 2 - Database failure

Symptom:
Root cause:
Investigation:
Resolution:
Verification:

## Lessons Learned
