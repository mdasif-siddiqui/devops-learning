import os

import psycopg
from flask import Flask, jsonify

app = Flask(__name__)


def connect_db():
    return psycopg.connect(
        host=os.environ["DB_HOST"],
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        connect_timeout=3
    )


@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to Day 13",
        "developer": "Asif Siddiqui",
        "application": "Flask and PostgreSQL"
    })


@app.route("/health")
def health():
    return jsonify({"status": "healthy"})


@app.route("/db")
def database():
    try:
        with connect_db() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT current_database(), version()")
                name, version = cur.fetchone()

        return jsonify({
            "status": "connected",
            "database": name,
            "version": version
        })

    except psycopg.Error:
        app.logger.exception("Database connection failed")
        return jsonify({
            "status": "database unavailable"
        }), 503
