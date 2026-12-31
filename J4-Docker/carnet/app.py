"""Carnet de bord : des notes enregistrées dans PostgreSQL."""
import os
import platform

import psycopg
from flask import Flask, redirect, render_template, request

app = Flask(__name__)


def connexion():
    return psycopg.connect(
        host=os.environ["DB_HOST"],
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        connect_timeout=3,
    )


with connexion() as base:
    base.execute(
        "CREATE TABLE IF NOT EXISTS notes ("
        "id serial PRIMARY KEY, texte text NOT NULL, "
        "cree timestamptz NOT NULL DEFAULT now())"
    )


@app.get("/")
def liste():
    with connexion() as base:
        notes = base.execute(
            "SELECT texte, to_char(cree, 'DD/MM HH24:MI') FROM notes ORDER BY id DESC"
        ).fetchall()
    return render_template("index.html", notes=notes, machine=platform.node())


@app.post("/")
def ajouter():
    texte = request.form.get("texte", "").strip()
    if texte:
        with connexion() as base:
            base.execute("INSERT INTO notes (texte) VALUES (%s)", (texte,))
    return redirect("/")


@app.get("/sante")
def sante():
    with connexion() as base:
        base.execute("SELECT 1")
    return "ok\n"
