from flask import Flask
from test import parser
import os

app = Flask(__name__)

@app.route('/')
def home():
    parser()
    return "Hello from Flask + Gunicorn"