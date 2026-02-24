from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello():
    return "Name: Rahee Shah, AppID: 101, Hobbies: Reading, Coding"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)
