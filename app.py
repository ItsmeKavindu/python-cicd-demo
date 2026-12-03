from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "Hello! Welcome to my automated CI/CD deployment project."


@app.route("/health")
def health():
    return {"status": "healthy"}


if __name__ == "__main__":
    app.run(debug=True)
