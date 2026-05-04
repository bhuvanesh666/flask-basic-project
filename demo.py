from flask import Flask ,render_template,request
from flask_mysqldb import MySQL  
import MySQLdb.cursors

app=Flask(__name__)
app.config['MYSQL_HOST']="localhost"
app.config['MYSQL_USER']="root"
app.config['MYSQL_PASSWORD']="root"
app.config['MYSQL_DB']="bhuvi"
mysql=MySQL(app)



@app.route("/demo")

def demofun():
    c=3+6
    return  render_template("home.html",name="nandha",age=c)


@app.route("/hello")

def demofun1():
    return  render_template("about.html")


@app.route("/getmethod",methods=["GET"])

def getmethod():
    name=request.args["name"]
    age=request.args["age"]
    print("name :",name,"age:",age)
    c=mysql.connection.cursor()
    c.execute("insert into person values( %s, %s )",(name,age))
    mysql.connection.commit()
    
    return  render_template("about.html")


@app.route("/postmethod",methods=["POST"])

def postmethod():
    name=request.form["name"]
    age=request.form["age"]
    print("name :",name,"age:",age)
    c=mysql.connection.cursor()
    c.execute("insert into person values( %s, %s )",(name,age))
    mysql.connection.commit()

    return  render_template("about.html")


@app.route("/all")
def viewall():
    
     c=mysql.connection.cursor()
     c.execute("select * from person")
     data=c.fetchall()
     print("data",data)
     return  render_template("all.html",data=data)


@app.route("/search",methods=["GET"])
def search():
     name=request.args["name"]
     c=mysql.connection.cursor()
     print("name:",name)
     c.execute("select * from person where name=%s",(name,))
     data=c.fetchall()
     print("data",data)
     return  render_template("all.html",data=data)


@app.route("/deletes",methods=["GET"])
def deletes():
     name=request.args["name"]
     c=mysql.connection.cursor()
     print("name:",name)
     c.execute("DELETE FROM person WHERE name=%s",(name,))
     mysql.connection.commit()
     m=f'{name} has deleted'
     return  render_template("about.html",msg=m)



@app.route("/updates",methods=["GET"])
def updates():
     name=request.args["name"]
     age=request.args["age"]
     c=mysql.connection.cursor()
     print("name:",name)
     c.execute("UPDATE person SET age= %s WHERE name=%s",(age,name))
     mysql.connection.commit()
     m=f'{name} is {age} years old'
     return  render_template("about.html",msg=m)







if __name__=="__main__":
    app.run()