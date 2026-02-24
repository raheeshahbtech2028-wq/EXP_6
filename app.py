from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Name: Rahee Shah<br>AppID:2405546</h1>"

if __name__ == "__main__":
    app.run(debug=True)
