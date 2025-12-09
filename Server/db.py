import sqlite3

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
        data = [record["entrant_name"], record["entrant_age"], record["guest_name"], record["random_token"]]
        self.cursor.execute("INSERT INTO Tickets (entrant_name, entrant_age, guest_name, random_token) VALUES (?, ?, ?, ?);", data)
        self.connection.commit()

    def delete_record(self, id):
        self.cursor.execute("DELETE FROM Tickets WHERE id = ?;", [id])
        self.connection.commit()

    def edit_record(self, id, record):
        self.cursor.execute("SELECT random_token FROM Tickets WHERE id = ?", [id])
        result = self.cursor.fetchone()
        if result:
            random_token = result[0]
        else:
            print("Unable to retrieve data for storage.")
            return
        data = [record["entrant_name"], record["entrant_age"], record["guest_name"], random_token, id]
        self.cursor.execute("UPDATE Tickets SET entrant_name=?, entrant_age=?, guest_name=?, random_token=? WHERE id = ?;", data)
        self.connection.commit()