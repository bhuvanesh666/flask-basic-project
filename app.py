from flask import Flask, render_template, request
from flask_mysqldb import MySQL

app = Flask(__name__)
app.config['MYSQL_HOST'] = "localhost"
app.config['MYSQL_USER'] = "root"
app.config['MYSQL_PASSWORD'] = "root"
app.config['MYSQL_DB'] = "bhuvi"
mysql = MySQL(app)


@app.route("/")
def home():
    return render_template("student_form.html")


@app.route("/insert_get", methods=["GET"])
def insert_get():
    name   = request.args["name"]
    age    = request.args["age"]
    degree = request.args["degree"]
    city   = request.args["city"]
    c = mysql.connection.cursor()
    c.execute("INSERT INTO profile VALUES (%s, %s, %s, %s)", (name, age, degree, city))
    mysql.connection.commit()
    msg = f"{name} inserted successfully (GET)"
    return render_template("student_form.html", msg=msg)


@app.route("/insert_post", methods=["POST"])
def insert_post():
    name   = request.form["name"]
    age    = request.form["age"]
    degree = request.form["degree"]
    city   = request.form["city"]
    c = mysql.connection.cursor()
    c.execute("INSERT INTO profile VALUES (%s, %s, %s, %s)", (name, age, degree, city))
    mysql.connection.commit()
    msg = f"{name} inserted successfully (POST)"
    return render_template("student_form.html", msg=msg)


@app.route("/delete", methods=["GET"])
def delete():
    name = request.args["name"]
    c = mysql.connection.cursor()
    c.execute("DELETE FROM profile WHERE name=%s", (name,))
    mysql.connection.commit()
    msg = f"{name} deleted successfully"
    return render_template("student_form.html", msg=msg)


@app.route("/update", methods=["GET"])
def update():
    name   = request.args["name"]
    age    = request.args["age"]
    degree = request.args["degree"]
    city   = request.args["city"]
    c = mysql.connection.cursor()
    c.execute("UPDATE profile SET age=%s, degree=%s, city=%s WHERE name=%s", (age, degree, city, name))
    mysql.connection.commit()
    msg = f"{name} updated successfully"
    return render_template("student_form.html", msg=msg)


@app.route("/viewall")
def viewall():
    c = mysql.connection.cursor()
    c.execute("SELECT * FROM profile")
    data = c.fetchall()
    return render_template("student_view.html", data=data, search_data=[], searched=False, searched_name="")

@app.route("/search", methods=["GET"])
def search():
    name = request.args["name"]
    c = mysql.connection.cursor()
    c.execute("SELECT * FROM profile WHERE name=%s", (name,))
    data = c.fetchall()
    print("data",data)
    return render_template("student_view.html", data=data, search_data=data, searched=True, searched_name=name)




if __name__ == "__main__":
    app.run(debug=True)