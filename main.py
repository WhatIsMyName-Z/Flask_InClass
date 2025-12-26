
from flask import Flask
from flask import render_template
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def index():
        name1 = 'Banpot'
        time1 = datetime.now()
        return render_template('index.html',name=name1,time=time1)

