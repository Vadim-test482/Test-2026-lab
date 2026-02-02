from flask import Flask
import os
import redis
import MySQLdb

app = Flask(__name__)

# ======================
# REDIS
# ======================
redis_host = os.getenv("REDIS_HOST", "redis")
r = redis.Redis(host=redis_host, port=6379, decode_responses=True)

# ======================
# DB
# ======================
db = MySQLdb.connect(
    host=os.getenv("DB_HOST", "db"),
    user=os.getenv("DB_USER", "appuser"),
    passwd=os.getenv("DB_PASS", "apppass"),
    db="appdb"
)

@app.route("/")
def index():
    r.incr("visits")
    visits = r.get("visits")

    cursor = db.cursor()
    cursor.execute("SELECT NOW()")
    current_time = cursor.fetchone()[0]

    return f"""
    <h1>Docker Compose Lesson 4</h1>
    <p>Visits counter (Redis): {visits}</p>
    <p>DB time (MariaDB): {current_time}</p>
    """

@app.route("/health")
def health():
    return "OK"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
