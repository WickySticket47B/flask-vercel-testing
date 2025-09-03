from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "Hello, Vercel!"


@app.route("/api")
def api():
    return "Hello, Vercel! from the API"


if __name__ == "__main__":
    app.run()
