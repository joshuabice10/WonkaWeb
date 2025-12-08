import sqlite3
import random

def dict_factory(cursor, row):
    fields = []
    for column in cursor.description:
        fields.append(column[0])

    result_dict = {}
    for i in range(len(fields)):
        result_dict[fields[i]] = row[i]

    return result_dict

class DB: 
    def __init__(self, dbfilename):
        self.dbfilename = dbfilename
        self.connection = sqlite3.connect(dbfilename)
        self.cursor = self.connection.cursor()

    def read_all_records(self):
        self.cursor.execute("SELECT * FROM Tickets")
        rows = self.cursor.fetchall()
        all = []
        for row in rows:
            d = dict_factory(self.cursor, row)
            all.append(d)
        return all
    
    def save_record(self, record):
        random_token = random.randint(0, 6)
        data = [record["entrant_name"], record["entrant_age"], record["guest_name"], random_token]
        self.cursor.execute("INSERT INTO Tickets (entrant_name, entrant_age, guest_name, random_token) VALUES (?, ?, ?, ?);", data)
        self.connection.commit()

    def delete_record(self, id):
        self.cursor.execute("DELETE FROM Tickets WHERE id = ?;", [id])
        self.connection.commit()
