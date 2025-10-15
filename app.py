# TCC Final Project

import flask
import pandas as pd
import numpy as np

app = flask.Flask("app")

# Load the dataset
df = pd.read_csv("data.csv")

# Generate genre options for the 'genre' dropdown menu
def get_genre_options():
    genres = sorted(df["track_genre"].unique().tolist())
    genre_options = ""
    for genre in genres:
        genre_options += '<option value="' + genre + '">' + genre + '</option>'
    return genre_options

# App core functionality
class SongExplorer:
    def __init__(self, df):
        self.df = df
        self.danceability = 0.5
        self.energy = 0.5
        self.instrumentalness = 0.5
        self.valence = 0.5
        self.genre = ""
    
    def set_user_input(self, danceability, energy, instrumentalness, valence, genre):
        self.danceability = danceability
        self.energy = energy
        self.instrumentalness = instrumentalness
        self.valence = valence
        self.genre = genre
    
    '''
    def display_user_input(self):
        results = "<p>Danceability: " + str(self.danceability) + "</p>"
        results += "<p>Energy: " + str(self.energy) + "</p>"
        results += "<p>Instrumentalness: " + str(self.instrumentalness) + "</p>"
        results += "<p>Valence: " + str(self.valence) + "</p>"
        results += "<p>Genre: " + str(self.genre) + "</p>"
        return results
    '''  
    def find_songs(self):        
        if self.genre:
            df = self.df[self.df['track_genre'] == self.genre]
        else:
            df = self.df
        input_vector = [self.danceability, self.energy, self.instrumentalness, self.valence]
        song_features = df[['danceability', 'energy', 'instrumentalness', 'valence']].values
        distances = np.sqrt(np.sum((song_features - input_vector) ** 2, axis=1))
        closest_indices = np.argsort(distances)[:10]   
        return df.iloc[closest_indices][['track_name', 'artists', 'track_genre']].copy()
    
explorer = SongExplorer(df)

def get_html(page_name):
    html_file = open("templates/" + page_name + ".html")
    content = html_file.read()
    html_file.close()
    return content

@app.route("/")
def home():
    html_page = get_html("index")
    return html_page.replace("$$GENRE_OPTIONS$$", get_genre_options()).replace("$$RESULTS$$", "")

@app.route("/search")
def search():
    html_page = get_html("index")
    explorer.set_user_input(
        float(flask.request.args.get("danceability_value", 0.5)),
        float(flask.request.args.get("energy_value", 0.5)),
        float(flask.request.args.get("instrumentalness_value", 0.5)),
        float(flask.request.args.get("valence_value", 0.5)),
        flask.request.args.get("genre_value", "")
    )
    songs_df = explorer.find_songs()
    results = songs_df.to_html(index=False)
    return html_page.replace("$$GENRE_OPTIONS$$", get_genre_options()).replace("$$RESULTS$$", results)