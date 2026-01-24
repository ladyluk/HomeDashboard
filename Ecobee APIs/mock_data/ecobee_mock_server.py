import json
import os
import requests
import time
import re

from flask import render_template, Flask, make_response, Response

app = Flask(__name__)

@app.route("/example")
def example():
    with open('example.json','r') as file:
        thermostats = json.load(file)
        response = app.response_class(
        response=json.dumps(thermostats),
        status=200,
        mimetype='application/json'
    )
    return response

if __name__ == '__main__':
    app.run(port=5001,debug=True)