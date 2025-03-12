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
    if request.method == "POST":
        if request.form.get("AddPlaylists"):
            playlistTitle = request.form["playlistTitle"]
            userId = request.form["userId"]

            # Insert
            query = "INSERT INTO Playlists (playlistTitle, userId) VALUES (%s, %s)"
            cur = mysql.connection.cursor()
            cur.execute(query, (playlistTitle, userId))
            mysql.connection.commit()

            return redirect("/playlists.j2")

    if request.method == "GET":
        # Query to select Playlists table
        query = "SELECT playlistId, playlistTitle, Users.username FROM Playlists INNER JOIN Users on Playlists.userId = Users.userId;"
        cur = mysql.connection.cursor()
        cur.execute(query)
        data = cur.fetchall()

        # Query to select userId, username from Users
        usersUsernameQuery = "SELECT userId, username FROM Users;"
        cur = mysql.connection.cursor()
        cur.execute(usersUsernameQuery)
        userUsernameData = cur.fetchall()

        return render_template("playlists.j2", data=data, userUsernameData=userUsernameData)

@app.route("/DeletePlaylistInfo/<int:playlistId>", methods=["POST"])
def DeletePlaylistInfo(playlistId):
    # Query to delete playlist by playlistId
    query = "DELETE FROM Playlists WHERE playlistId = '%s';"
    cur = mysql.connection.cursor()
    cur.execute(query, (playlistId,))
    mysql.connection.commit()

    return redirect("/playlists.j2")

@app.route("/UpdatePlaylistInfo/<int:playlistId>", methods=["POST", "GET"])
def UpdatePlaylistInfo(playlistId):
    if request.method == "GET":
        # Query to select a playlist from Playlists table by playlistId
        query = "SELECT * FROM Playlists WHERE playlistId = '%s';"
        cur = mysql.connection.cursor()
        cur.execute(query, (playlistId,))
        playlistUpdateData = cur.fetchall()

        return render_template("/playlists.j2", playlistUpdateData=playlistUpdateData)

    if request.method == "POST":
        # Assing inputs from playlists
        playlistTitle = request.form["playlistTitle"]
        userId = request.form["userId"]

        # Query
        query = "UPDATE Playlists SET playlistTitle = %s, userId = %s WHERE playlistId = '%s';"
        cur = mysql.connection.cursor()
        cur.execute(query, (playlistTitle, userId, playlistId))
        mysql.connection.commit()

        return redirect("/playlists.j2")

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
        playlistSongsData = cur.fetchall()
        print(playlistSongsData)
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
        return render_template("playlistsongs.j2", playlistSongsData=playlistSongsData, playlistTitleData=playlistTitleData, songsData=songsData)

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
    if request.method == "POST":
        if request.form.get("AddArtistSong"):
            # assigns input from the forms
            artistId = request.form["artistId"]
            songId = request.form["songId"]

            # insert based on these
            query = "INSERT INTO ArtistSongs (artistId, songId) VALUES (%s,%s);"
            cur = mysql.connection.cursor()
            cur.execute(query, (artistId, songId))
            mysql.connection.commit()

            return redirect("/artistsongs.j2")

    if request.method == "GET":
        query = "SELECT Artists.artistName, Songs.title as songTitle, Artists.artistId, Songs.songId FROM ArtistSongs INNER JOIN Artists on ArtistSongs.artistId = Artists.artistId INNER JOIN Songs on ArtistSongs.songId = Songs.songId;"
        cur = mysql.connection.cursor()
        cur.execute(query)
        data = cur.fetchall()

        # getting dropdowns
        artistNameQuery = "SELECT artistId, artistName FROM Artists;"
        cur = mysql.connection.cursor()
        cur.execute(artistNameQuery)
        artistNameData = cur.fetchall()

        songTitleQuery = "SELECT songId, title FROM Songs;"
        cur = mysql.connection.cursor()
        cur.execute(songTitleQuery)
        songTitleData = cur.fetchall()

        return render_template("artistsongs.j2", data=data, artistNameData=artistNameData, songTitleData=songTitleData)
    
@app.route("/DeleteArtistSongs/<int:artistId>/<int:songId>", methods=["POST"])
def DeleteArtistSongs(artistId, songId):
    query = "DELETE FROM ArtistSongs WHERE artistId = %s and songId = %s;"
    cur = mysql.connection.cursor()
    cur.execute(query, (artistId, songId))
    mysql.connection.commit()
    
    return redirect("/artistsongs.j2")

# @app.route("/UpdateArtistSongs/<int:artistid>/<int:songId>", methods=["POST", "GET"])
# def UpdateArtistSongs(artistId, songId):
#     if request.method == "GET":
#         query = "SELECT ArtistSongs.*, Artists.name, Songs.title FROM ArtistSongs INNER JOIN Artists ON ArtistSongs.artistId = Artists.artistId INNER JOIN Songs ON ArtistSongs.songId = Songs.songId Where artistId = '%s' AND songId = '%s';"
#         cur = mysql.connection.cursor()
#         cur.execute(query, (artistId, songId))
#         ArtistSongUpdateData = cur.fetchall()

#         artistDropQuery = "SELECT artistId, artistName from Artists"
#         cur = mysql.connection.cursor()
#         cur.execute(artistDropQuery)
#         artistNameVals = cur.fetchall()

#         songDropQuery = "SELECT songId, title from Songs"
#         cur = mysql.connection.cursor()
#         cur.execute(songDropQuery)
#         songTitleVals = cur.fetchall()

#         return render_template("/artistsongs.j2", ArtistSongUpdateData=ArtistSongUpdateData, artistNameVals=artistNameVals, songTitleVals=songTitleVals)
    
#     if request.method == "POST":
#         newArtist = request.form["newArtistId"]
#         newSong = request.form["newSongongId"]
#         query = "UPDATE ArtistSongs SET artistId = %s, songId = %s WHERE artistId = %s and songId = %s;"
#         cur = mysql.connection.cursor()
#         cur.execute(query, (newArtist, newSong, artistId, songId))
#         mysql.connection.commit()

#         return redirect("/artistsongs.j2")

# route for updating ArtistSongs
@app.route("/UpdateArtistSongs/<int:artistIdUpdate>/<int:songIdUpdate>", methods=["POST", "GET"])
def UpdateArtistSongs(artistIdUpdate, songIdUpdate):
    if request.method == "POST":
        # Assigns the input data from the PlaylistSongs form
        newArtistId = request.form["newArtistId"]
        newSongId = request.form["newSongId"]

        print(newArtistId)
        print(newSongId)
        print("THIS IS WORKING!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
        # Query to update a PlaylistSongs's information by playlistSongsId
        query = "UPDATE ArtistSongs SET artistId = %s, songId = %s WHERE artistId = %s and songId = %s;"
        cur = mysql.connection.cursor()
        cur.execute(query, (newArtistId, newSongId, artistIdUpdate, songIdUpdate))
        mysql.connection.commit()

        return redirect("/artistsongs.j2")

@app.route("/artists.j2", methods=["POST", "GET"])
def artists():
    if request.method == "POST":
        # assign inputs
        artistName = request.form["artistName"]
        artistBio = request.form["artistBio"]

        # insert
        query = "INSERT INTO Artists (artistName, artistBio) VALUES (%s, %s);"
        cur = mysql.connection.cursor()
        cur.execute(query, (artistName, artistBio))
        mysql.connection.commit()

        return redirect("/artists.j2")
    
    if request.method == "GET":
        query = "SELECT artistId, artistName, artistBio FROM Artists"
        cur = mysql.connection.cursor()
        cur.execute(query)
        data = cur.fetchall()

        # Renders artists table page
        return render_template("artists.j2", data=data)
    
@app.route("/DeleteArtistInfo/<int:artistId>", methods=["POST"])
def DeleteArtistInfo(artistId):
    # Query to delete artist by id
    query = "DELETE FROM Artists WHERE artistId = '%s';"
    cur = mysql.connection.cursor()
    cur.execute(query, (artistId,))
    mysql.connection.commit()

    return redirect("/artists.j2")

@app.route("/UpdateArtistInfo/<int:artistId>", methods=["POST", "GET"])
def UpdateArtistInfo(artistId):
    if request.method == "GET":
        # get artist based on artistId
        query = "SELECT * FROM Artists WHERE artistId = '%s';"
        cur = mysql.connection.cursor()
        cur.execute(query, (artistId,))
        artistUpdate = cur.fetchall()

        return render_template("/artists.j2", artistUpdate=artistUpdate)
    
    if request.method == "POST":
        # Assings inupt data
        artistName = request.form["artistName"]
        artistBio = request.form["artistBio"]

        # update artist info by artistId
        query = "UPDATE Artists SET artistName = %s, artistBio = %s WHERE artistID = '%s';"
        cur = mysql.connection.cursor()
        cur.execute(query, (artistName, artistBio, artistId))
        mysql.connection.commit()

        return redirect("/artists.j2")

# Listener
if __name__ == "__main__":

    #Start the app on port 56983, it will be different once hosted
    app.run(port=56988, debug=True)