# TCC Final Project

import flask
import pandas as pd

app = flask.Flask("app")

# Load the dataset
df = pd.read_csv("data.csv")

def get_html(page_name):
    html_file = open("templates/" + page_name + ".html")
    content = html_file.read()
    html_file.close()
    return content

# Generate genre options for the 'genre' dropdown menu
def get_genre_options():
    genres = sorted(df["track_genre"].unique().tolist())
    genre_options = ""
    for genre in genres:
        genre_options += '<option value="' + genre + '">' + genre + '</option>'
    return genre_options

@app.route("/")
def home():
    html_page = get_html("index")
    return html_page.replace("$$GENRE_OPTIONS$$", get_genre_options()).replace("$$RESULTS$$", "")

@app.route("/search")
def search():
    html_page = get_html("index")

    # Get values from the sliders
    danceability = float(flask.request.args.get("danceability_value", 0.5))
    energy = float(flask.request.args.get("energy_value", 0.5))
    instrumentalness = float(flask.request.args.get("instrumentalness_value", 0.5))
    valence = float(flask.request.args.get("valence_value", 0.5))
    genre = flask.request.args.get("genre_value", "")

    # Print the values in $$RESULTS$$
    results = "<p>Danceability: " + str(danceability) + "</p>"
    results += "<p>Energy: " + str(energy) + "</p>"
    results += "<p>Instrumentalness: " + str(instrumentalness) + "</p>"
    results += "<p>Valence: " + str(valence) + "</p>"
    results += "<p>Genre: " + genre + "</p>"

    return html_page.replace("$$GENRE_OPTIONS$$", get_genre_options()).replace("$$RESULTS$$", results)