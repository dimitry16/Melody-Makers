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

app.config['MYSQL_HOST'] = '127.0.0.1'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'Taco@AKTuesday#1'
app.config['MYSQL_DB'] = 'Melody_Makers'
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
            # Assigns the input data from the user form
            username = request.form["username"]
            firstName = request.form["firstName"]
            lastName = request.form["lastName"]
            userBio = request.form["userBio"]

            # Insert data from form into the database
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

# route for deleting user
@app.route("/DeleteUserInfo/<int:userId>", methods=["POST"])
def DeleteUserInfo(userId):
    # Query to delete user by userId
    query = "DELETE FROM Users WHERE userId = '%s';"
    cur = mysql.connection.cursor()
    cur.execute(query, (userId,))
    mysql.connection.commit()

    return redirect("/users.j2")

# route for updating user
@app.route("/UpdateUserInfo/<int:userId>", methods=["POST", "GET"])
def UpdateUserInfo(userId):
    # if request.method == "GET":
    #     # Query to select a user from Users table by userId
    #     query = "SELECT * FROM Users WHERE userId = '%s'"
    #     cur = mysql.connection.cursor()
    #     cur.execute(query, (userId,))
    #     dataUpdate = cur.fetchall()
    #     print(dataUpdate)
    #     return render_template("/users.j2", data=dataUpdate)

    if request.method == "POST":
        # Assigns the input data from the user form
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

# route for playlistsongs page
@app.route("/playlistsongs.j2", methods=["POST", "GET"])
def playlistsongs():
    if request.method == "POST":
        # Executes if the Save new PlaylistSongs button is pressed
        if request.form.get("AddPlaylistSong"):
            # Assigns the input data from the playlistsongs form
            playlistId = request.form["playlistId"]
            songId = request.form["songId"]

            # Insert data from form into the database
            query = "INSERT INTO PlaylistSongs (playlistId, songId) VALUES (%s, %s);"
            cur = mysql.connection.cursor()
            cur.execute(query, (playlistId, songId))
            mysql.connection.commit()

            return redirect("/playlistsongs.j2")

    if request.method == "GET":
        # Query to join Playlists and Songs tables to display in playlistSongs table
        query = "SELECT playlistSongsId, Playlists.playlistTitle, Songs.title as songTitle FROM PlaylistSongs INNER JOIN Playlists on PlaylistSongs.playlistId = Playlists.playlistId INNER JOIN Songs on PlaylistSongs.songId = Songs.songId;"
        cur = mysql.connection.cursor()
        cur.execute(query)
        data = cur.fetchall()

        # Query to selects playlistId, playlistTitle from Playlists table
        playlistTitleQuery = "SELECT playlistId, playlistTitle FROM Playlists;"
        cur = mysql.connection.cursor()
        cur.execute(playlistTitleQuery)
        playlistTitleData = cur.fetchall()

        # Query to selects songId, title from Songs table
        playlistTitleQuery = "SELECT songId, title FROM Songs;"
        cur = mysql.connection.cursor()
        cur.execute(playlistTitleQuery)
        songsData = cur.fetchall()

        # Renders playlistsongs table page
        return render_template("playlistsongs.j2", data=data, playlistTitleData=playlistTitleData, songsData=songsData)

# route for deleting user
@app.route("/DeletePlaylistSongs/<int:playlistSongsId>", methods=["POST"])
def DeletePlaylistSongs(playlistSongsId):
    # Query to delete user by userId
    query = "DELETE FROM PlaylistSongs WHERE playlistSongsId = '%s';"
    cur = mysql.connection.cursor()
    cur.execute(query, (playlistSongsId,))
    mysql.connection.commit()

    return redirect("/playlistsongs.j2")

# route for updating PlaylistSong
@app.route("/UpdatePlaylistSong/<int:playlistSongsId>", methods=["POST", "GET"])
def UpdatePlaylistSong(playlistSongsId):
    if request.method == "POST":
        # Assigns the input data from the PlaylistSongs form
        playlistId = request.form["playlistId"]
        songId = request.form["songId"]

        # Query to update a PlaylistSongs's information by playlistSongsId
        query = "UPDATE PlaylistSongs SET playlistId = %s, songId = %s WHERE playlistSongsId = '%s';"
        cur = mysql.connection.cursor()
        cur.execute(query, (playlistId, songId, playlistSongsId))
        mysql.connection.commit()

        return redirect("/playlistsongs.j2")

@app.route("/songs.j2", methods=["POST", "GET"])
def songs():
    if request.method == "POST":
        # Executes if the Save new User button is pressed
        if request.form.get("NewSong"):
            # Assigns the input data from the user form
            title = request.form["title"]
            duration = request.form["duration"]
            releaseDate = request.form["releaseDate"]

            # Insert data from form into the database
            query = "INSERT INTO Songs(title, duration, releaseDate) VALUES(%s, %s, %s)"
            cur = mysql.connection.cursor()
            cur.execute(query, (title, duration, releaseDate))
            mysql.connection.commit()

            return redirect("/songs.j2")

    if request.method == "GET":
        # Query to selects all the users from Users table
        query = "SELECT songId, title, duration, releaseDate FROM Songs;"
        cur = mysql.connection.cursor()
        cur.execute(query)
        data = cur.fetchall()

        # Renders songs table page
        return render_template("songs.j2", data=data)

# route for updating Songs
@app.route("/UpdateSongs/<int:songId>", methods=["POST", "GET"])
def UpdateSongs(songId):
    if request.method == "POST":
        # Assigns the input data from the Songs form
        title = request.form["title"]
        duration = request.form["duration"]
        releaseDate = request.form["releaseDate"]

        # Query to update a Songs's information by songId
        query = "UPDATE Songs SET title = %s, duration = %s, releaseDate = %s WHERE songId = %s"
        cur = mysql.connection.cursor()
        cur.execute(query, (title, duration, releaseDate, songId))
        mysql.connection.commit()

        return redirect("/songs.j2")

# route for deleting a Song
@app.route("/DeleteSongInfo/<int:songId>", methods=["POST"])
def DeleteSongInfo(songId):
    # Query to delete a Song by songId
    query = "DELETE FROM Songs WHERE songId = '%s';"
    cur = mysql.connection.cursor()
    cur.execute(query, (songId,))
    mysql.connection.commit()

    return redirect("/songs.j2")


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