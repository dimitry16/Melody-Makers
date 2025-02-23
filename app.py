# Group: 20
# Members: Yasser Hernandez (hernayas), Anish Ramanadham
# Citation for the following code below.
# Date: 02/23/2025
# Modeled after code provided in CS340 GitHub repo
# Source URL: https://github.com/osu-cs340-ecampus/flask-starter-app

from flask import Flask, render_template, json, redirect
from flask_mysqldb import MySQL
from flask import request
import os

app = Flask(__name__)

app.config['MYSQL_HOST'] = ''
app.config['MYSQL_USER'] = ''
app.config['MYSQL_PASSWORD'] = ''
app.config['MYSQL_DB'] = ''
app.config['MYSQL_CURSORCLASS'] = "DictCursor"


mysql = MySQL(app)

# Routes
@app.route("/")
def home():
    # Renders Home page
    return render_template("index.j2")

# route for users page
@app.route("/users.j2", methods=["POST", "GET"])
def users():
    if request.method == "POST":
        # Executes if the Save new User button is pressed
        if request.form.get("NewUser"):
            # Assignes the input data from the user form
            username = request.form["username"]
            firstName = request.form["firstName"]
            lastName = request.form["lastName"]
            userBio = request.form["userBio"]

            # Insert data from form to the database
            query = "INSERT INTO Users (username, firstName, lastName, userBio) VALUES (%s, %s,%s,%s)"          
            cur = mysql.connection.cursor()
            cur.execute(query, (username, firstName, lastName, userBio))
            mysql.connection.commit()

            return redirect("/users.j2")

    if request.method == "GET":
        # Query to selects all the users from Users table
        query = "SELECT userId, username, firstName, lastName, userBio FROM Users;"
        cur = mysql.connection.cursor()
        cur.execute(query)
        data = cur.fetchall()

        # Renders user table
        return render_template("users.j2", data=data)


@app.route("/DeleteUserInfo/<int:userId>", methods=["POST"])
def DeleteUserInfo(userId):
    # Query to delete user by userId
    query = "DELETE FROM Users WHERE userId = '%s';"
    cur = mysql.connection.cursor()
    cur.execute(query, (userId,))
    mysql.connection.commit()

    return redirect("/users.j2")


@app.route("/UpdateUserInfo/<int:userId>", methods=["POST", "GET"])
def UpdateUserInfo(userId):
    if request.method == "GET":
        # Query to select a user from Users table by userId
        query = "SELECT * FROM Users WHERE userId = '%s'"
        cur = mysql.connection.cursor()
        cur.execute(query, (userId,))
        dataUpdate = cur.fetchall()

        return render_template("/users.j2", data=dataUpdate)

    if request.method == "POST":
        # Assignes the input data from the user form
        username = request.form["username"]
        firstName = request.form["firstName"]
        lastName = request.form["lastName"]
        userBio = request.form["userBio"]

        # Query to update a user's information by userId
        query = "UPDATE Users SET username = %s, firstName = %s, lastName = %s, userBio = %s WHERE userId = '%s';"
        cur = mysql.connection.cursor()
        cur.execute(query, (username, firstName, lastName, userBio, userId))
        mysql.connection.commit()

        return redirect("/users.j2")
@app.route("/playlists.j2", methods=["POST", "GET"])
def playlists():

    # Renders user table
    return render_template("playlists.j2")

@app.route("/playlistsongs.j2", methods=["POST", "GET"])
def playlistsongs():

    # Renders playlistsongs table page
    return render_template("playlistsongs.j2")

@app.route("/songs.j2", methods=["POST", "GET"])
def songs():

    # Renders songs table page
    return render_template("songs.j2")

@app.route("/artistsongs.j2", methods=["POST", "GET"])
def artistsongs():

    # Renders artistsongs table page
    return render_template("artistsongs.j2")

@app.route("/artists.j2", methods=["POST", "GET"])
def artists():

    # Renders artists table page
    return render_template("artists.j2")

# Listener
if __name__ == "__main__":

    #Start the app on port 56983, it will be different once hosted
    app.run(port=56988, debug=True)