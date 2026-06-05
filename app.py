import os
from random import randint
from flask import Flask, flash, redirect, render_template, request, session, abort

basedir = os.path.abspath(os.path.dirname(__file__))

app = Flask(__name__, template_folder=os.path.join(basedir, 'templates'))

@app.route("/")
def index():
    return "Flask App!"

@app.route("/hello/<string:name>/")
def hello(name):
    quotes = [ "'Bad programmers worry about the code. Good programmers worry about data structures and their relationships. -- Linus Torvalds ",
"'Computer science is no more about computers than astronomy is about telescopes' --  Edsger Dijkstra ",
"'To understand recursion you must first understand recursion..' -- Unknown",
"'You look at things that are and ask, why? I dream of things that never were and ask, why not?' -- Unknown",
"'Mathematics is the key and door to the sciences.' -- Galileo Galilei",
"'Not everyone will understand your journey. Thats fine. Its not their journey to make sense of. Its yours.' -- Unknown"  ]
    
    randomNumber = randint(0,len(quotes)-1)
    quote = quotes[randomNumber]
    
    return render_template(
        'template.html', **locals()
        )

@app.route("/members/")
def members():
    return "Members"

@app.route("/members/<string:name>/")
def get_member(name):
    return name

if __name__ == "__main__":
    app.run()

