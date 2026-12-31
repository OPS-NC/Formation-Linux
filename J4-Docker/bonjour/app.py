"""Affiche un message et compte les visites dans un fichier."""
import os
import platform

from flask import Flask

app = Flask(__name__)
MESSAGE = os.environ.get("MESSAGE", "Bonjour")
FICHIER = "/data/visites"


@app.route("/")
def accueil():
    visites = 1
    if os.path.exists(FICHIER):
        with open(FICHIER) as f:
            visites = int(f.read()) + 1
    with open(FICHIER, "w") as f:
        f.write(str(visites))
    return (
        f"{MESSAGE}\n"
        f"Machine : {platform.node()}\n"
        f"Noyau   : {platform.release()}\n"
        f"Visites : {visites}\n",
        200,
        {"Content-Type": "text/plain; charset=utf-8"},
    )
