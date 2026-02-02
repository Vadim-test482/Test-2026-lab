from flask import Flask
import os
import time
import redis
import MySQLdb

app = Flask(__name__)

# ---------------------------
# Redis
# ---------------------------
redis_host = os.getenv("REDIS_HOST", "redis")
r = redis.Redis(host=redis_host, port=6379, decode_responses=True)

# ---------------------------
# MariaDB connect with retry
# ---------------------------
def connect_with_retry():
    host = os.getenv("DB_HOST", "db")
    name = os.getenv("DB_NAME", "appdb")
    user = os.getenv("DB_USER", "appuser")
    pw   = os.getenv("DB_PASSWORD", "apppass")

    for i in range(10):
        try:
            print(f"Trying DB connect {i+1}/10...")
            conn = MySQLdb.connect(host=host, user=user, passwd=pw, db=name, connect_timeout=3)
            print("DB connected!")
            return conn
        except Exception as e:
            print("DB not ready yet:", e)
            time.sleep(3)

    raise RuntimeError("Cannot connect to DB after retries")

db = connect_with_retry()

@app.route("/")
def index():
    # Redis counter
    r.incr("visits")
    visits = r.get("visits")

    # DB time
    cur = db.cursor()
    cur.execute("SELECT NOW()")
    db_time = cur.fetchone()[0]

    return f"""
    <h1>Docker Compose Lab 4</h1>
    <p>Visits counter (Redis): <b>{visits}</b></p>
    <p>DB time (MariaDB): <b>{db_time}</b></p>
    """

@app.route("/health")
def health():
    return "OK"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
