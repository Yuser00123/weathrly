from flask import Flask, render_template
import requests
import os

app = Flask(__name__)

@app.route('/')
def homepage():
    return render_template('index.html', l_or_h='loading')

if __name__ == '__main__':
    app.run(debug=True)