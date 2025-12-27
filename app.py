from flask import Flask, flash, request, redirect, url_for

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/')
def hello_world():
    """Returns a simple greeting message for the home page."""
    return 'Hello, World!'

@app.route('/api/estimateCalories')
def estimateCalories():
    """Sends image to the gemini API and returns JSON array with components of food and their respective calories"""
    return {"name": "hi"}

if __name__ == '__main__':
    app.run(debug=True)

