import json
import os
import requests
import time
import re

from flask import render_template, Flask, make_response, Response

app = Flask(__name__)

@app.route("/info")
def info():
    res = {}
    # converting response into json string
    response = app.response_class(
        response=json.dumps(res),
        status=200,
        mimetype='application/json'
    )
    return response

@app.route('/metrics')
def metrics():
    example = requests.get('http://localhost:5001/example')
    thermostats = json.dumps({})
    if example.status_code == 200:
        thermostats = example.json()
        return 'accessed example server'
    else:
        with open('example.json','r') as file:
            thermostats = json.load(file)
        return 'accessed example.json'

if __name__ == '__main__':
    app.run(port=5002,debug=True)