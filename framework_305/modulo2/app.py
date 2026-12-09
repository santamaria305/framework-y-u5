from flask import Flask
app= Flask(__name__)
@app.route("/")
def inicio():
    return'<a href="/acerca">ACERCA</a>'
@app.route("/acerca")
def acerca():
    return"<h1>seccion acerca</h1>"