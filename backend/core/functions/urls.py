
from flask import request
from flask_cors import cross_origin
from .controllers import ussd
from app import app

@cross_origin()
@app.route("/ussd", methods=["POST"])
def call_ussd():
    if request.method == 'POST': return ussd()
    else: return 'Method is Not Allowed'