from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def index():
    return """
    <h1>Docker Compose Lesson 2</h1>
    <p>Це проста Flask-аплікація за Nginx reverse proxy.</p>
    <p>Мережа: front_net + back_net, окремий сервіс БД.</p>
    """

@app.route("/env")
def show_env():
    db_host = os.getenv("MYSQL_HOST", "не задано")
    db_name = os.getenv("MYSQL_DATABASE", "не задано")
    return f"<p>DB host: {db_host}</p><p>DB name: {db_name}</p>"

if __name__ == "__main__":
    # Локальний запуск (поза Docker) – не обов'язково
    app.run(host="0.0.0.0", port=5000)
