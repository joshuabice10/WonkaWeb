# WonkaWeb

Final Practical for SE 3200, Willy Wonka website

## Resource

**Ticket**

Attributes:

- entrant_name (string)
- entrant_age (integer)
- guest_name (string)
- random_token (integer)

## Schema

```sql
CREATE TABLE Tickets (
id INTEGER PRIMARY KEY AUTOINCREMENT,
entrant_name TEXT,
entrant_age INTEGER,
guest_name TEXT,
random_token INTEGER);
```

## REST Endpoints

| Name                           | Method | Path              |
| ------------------------------ | ------ | ----------------- |
| Retrieve collection of tickets | GET    | /tickets          |
| Create a new ticket member     | POST   | /tickets/_\<id\>_ |
| Create or retrieve session     | GET    | /sessions         |
