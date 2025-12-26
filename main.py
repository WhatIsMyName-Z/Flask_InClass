
from flask import Flask
from flask import render_template

app = Flask(__name__)

@app.route("/")
def index():
        name1 = 'Banpot'
        return render_template('index.html',name=name1)

