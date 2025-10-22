from flask import Flask, send_from_directory, request, render_template
import urllib.parse
from base64 import b64decode

app = Flask(__name__, static_folder='static')

@app.route('/')
def index():
    """
    Return the main page.

    Returns
    ---------
        homepage (html).
    """
    return send_from_directory("templates", 'index.html')

@app.route('/success', methods=['GET'])
def success():

    """
    Return sucess page. Missing verification step for the JWT token.

    Return
    ---------
        sucess page (html).

    """
    username = request.args.get('username')
    email = request.args.get('email')
    
    
    return render_template("sucess.html", username=username, email=email)

@app.route('/<path:path>')
def static_files(path):
    return send_from_directory(app.static_folder, path)


app.run(ssl_context="adhoc", host="0.0.0.0")