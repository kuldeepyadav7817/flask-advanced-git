from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return "Hello, Git Assignment!"
    @app.route('/submittodoitem', methods=['POST'])
def submit_todo():
    return "Saved!"

if __name__ == '__main__':
    app.run(debug=True)