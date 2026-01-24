import json
import os
import requests
import time
import re

from flask import render_template, Flask, make_response, Response
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)

API_FILE = "Beestat_API_Key.txt"
URL = "https://api.beestat.io/"
THERMOSTAT_READ = '{"resource":"thermostat","method":"read_id","alias":"thermostats"}'
SENSOR_READ = '{"resource":"sensor","method":"read_id","alias":"sensors"}'
THERMOSTAT_SYNC = '{"resource":"thermostat","method":"sync","alias":"thermostats"}'
SENSOR_SYNC = '{"resource":"sensor","method":"sync","alias":"sensors"}'


try:
    API_KEY = os.environ["API_KEY"]
except KeyError as e:
    print(f"API_KEY not found in environment variables: {e}")

SYNC_URL = f'{URL}?api_key={API_KEY}&batch=[{THERMOSTAT_SYNC},{SENSOR_SYNC}]'
READ_URL = f'{URL}?api_key={API_KEY}&batch=[{THERMOSTAT_READ},{SENSOR_READ}]'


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
    beestat_sync = requests.get(SYNC_URL)
    if beestat_sync.ok:                                    
        beestat = requests.get(READ_URL)
        thermostats = json.dumps({})
        if beestat.ok:
            response = app.response_class(  
                response=json.dumps(thermostats),
                status=200,
                mimetype='application/json'
            )
            return response
        else:
            response = app.response_class(
                response=json.dumps(thermostats),
                status=500,
                mimetype='application/json'
            )
            return response

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002, debug=True)