from flask import Flask
from flask import request
from flask import g
from db import DB
import random
from session_store import SessionStore


app = Flask(__name__)
session_store = SessionStore()

def load_session_data():
    session_id = None
    session_data = None

    authorization_header = request.headers.get("Authorization")
    if authorization_header and authorization_header.startswith('Bearer '):
        session_id = authorization_header.removeprefix('Bearer ')
    else:
        session_id = None

    if session_id: 
        session_data = session_store.get_session_data(session_id)
        
    g.session_id  = session_id
    g.session_data = session_data

def create_session_data():
    session_id = session_store.create_session()
    session_data = session_store.get_session_data(session_id)
    
    g.session_id  = session_id
    g.session_data = session_data

@app.before_request
def before_request_function():
    if request.method == "OPTIONS":
        response = app.response_class("", status=204)
        response.headers["Access-Control-Allow-Origin"] = "*"
        response.headers["Access-Control-Allow-Methods"] = "GET,POST,OPTIONS"
        response.headers["Access-Control-Allow-Headers"] = "Content-Type, Authorization"
        return response
    load_session_data()

@app.after_request
def after_request_func(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "GET,POST,OPTIONS"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type, Authorization"
    return response

@app.route("/tickets/<int:id>", methods=["OPTIONS"])
def do_preflight(id):
    return '', 204, {"Access-Control-Allow-Origin": "*", 
                     "Access-Control-Allow-Methods": "PUT, DELETE", 
                     "Access-Control-Allow-Headers": "Content-Type"}

@app.route("/tickets", methods=["GET"])
def get_tickets():
    db = DB("tickets.db")
    trails = db.read_all_records()
    return trails, {"Access-Control-Allow-Origin":"*"}

@app.route("/tickets", methods=["POST"])
def create_ticket():
    db = DB("tickets.db")
    random_token = random.randint(0, 6)
    data = {"entrant_name": request.form["entrant_name"],
    "entrant_age": request.form["entrant_age"],
    "guest_name": request.form["guest_name"],
    "random_token": random_token}
    db.save_record(data)

    return "Created", 201, {"Access-Control-Allow-Origin":"*"}

@app.route("/sessions", methods=["GET"])
def retrieveSession():
    load_session_data()
    if g.session_id:
        return "The Oompa Loompas have already received your ticket.", 403, {"Access-Control-Allow-Origin":"*"}
    create_session_data()
    return {
        "id": g.session_id,
        "data": g.session_data
    }, 200, {"Access-Control-Allow-Origin": "*"}

@app.errorhandler(404)
def not_found(e):
    return "Not Found", 404

def main():
    app.run()

main()