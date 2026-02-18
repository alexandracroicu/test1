from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Prima mea aplicatie web cu Python 🚀"

if __name__ == "__main__":
    app.run(debug=True)