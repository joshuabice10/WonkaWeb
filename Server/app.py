from flask import Flask
from flask import request
from db import DB

app = Flask(__name__)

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
    print(request.form)
    data = {"entrant_name": request.form["entrant_name"],
    "entrant_age": request.form["entrant_age"],
    "guest_name": request.form["guest_name"]}
    db.save_record(data)

    return "Created", 201, {"Access-Control-Allow-Origin":"*"}

@app.route("/tickets/<int:id>", methods=["DELETE"])
def delete_ticket(id):
    db = DB("tickets.db")
    db.delete_record(id)
    return "Deleted", 200, {"Access-Control-Allow-Origin":"*"}

def main():
    app.run()

main()