from flask import Flask, render_template, request

from sql_generator import generate_sql
from db import run_query
from analytics import export_csv

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    result = None
    columns = []
    sql = ""

    if request.method == "POST":

        user_query = request.form["query"]

        with open("query_history.csv", "a") as f:
            f.write(user_query + "\n")

        sql = generate_sql(user_query)

        columns, result = run_query(sql)

        print("Columns:", columns)
        print("Result:", result)

        if not isinstance(result, str):
            export_csv(columns, result)

    return render_template(
        "index.html",
        result=result,
        columns=columns,
        sql=sql
    )

if __name__ == "__main__":
    app.run(debug=True)