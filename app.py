import os
from flask import Flask, flash, redirect, render_template, request, session, abort

basedir = os.path.abspath(os.path.dirname(__file__))

app = Flask(__name__, template_folder=os.path.join(basedir, 'templates'))

@app.route("/")
def index():
    return "Flask App!"

@app.route("/hello/<string:name>/")
def hello(name):
    return render_template(
        'template.html', name=name
        )

@app.route("/members/")
def members():
    return "Members"

@app.route("/members/<string:name>/")
def get_member(name):
    return name

if __name__ == "__main__":
    app.run()

