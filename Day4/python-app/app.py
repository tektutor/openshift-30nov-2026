from flask import Flask, jsonify, json
import mysql.connector
import os

app = Flask(__name__)

@app.route("/")
def listAlltrainings():
    return getTrainings()

def getTrainings(): 
    db_service_name = os.environ.get("DB_SERVICE_NAME", "abc")
    username = os.environ.get("USERNAME", "dummy")
    passwd = os.environ.get("PASSWORD", "abc")
    db_name = os.environ.get("DBNAME", "xyz") 
    cnx = mysql.connector.connect(user=username, password=passwd, host=db_service_name, database=db_name)
    cursor = cnx.cursor()

    query = ("SELECT * FROM trainings")

    cursor.execute(query)

    columns = [col[0] for col in cursor.description]
    rows = [dict(zip(columns,row)) for row in cursor.fetchall()]

    cursor.close()
    cnx.close()

    json_output = json.dumps(rows, indent=2, default=str)
    return json_output


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8090, debug=False)
