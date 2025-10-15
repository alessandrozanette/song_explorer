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
    
    def display_user_input(self):
        return "<div class='user-input'><h3>Your Search Criteria:</h3><p>Danceability: " + str(self.danceability) + " | Energy: " + str(self.energy) + " | Instrumentalness: " + str(self.instrumentalness) + " | Valence: " + str(self.valence) + " | Genre: " + (self.genre if self.genre else 'All genres') + "</p></div>"
    
    def find_songs(self):        
        if self.genre:
            df = self.df[self.df['track_genre'] == self.genre]
        else:
            df = self.df
        input_vector = [self.danceability, self.energy, self.instrumentalness, self.valence]
        song_features = df[['danceability', 'energy', 'instrumentalness', 'valence']].values
        distances = np.sqrt(np.sum((song_features - input_vector) ** 2, axis=1))
        closest_indices = np.argsort(distances)[:10]   
        result = df.iloc[closest_indices][['track_name', 'artists', 'track_genre']].copy()
        closest_distances = distances[closest_indices]
        max_distance = 2.0
        result['match'] = ((max_distance - closest_distances) / max_distance * 100).round(2)
        result.columns = ['Song', 'Artist', 'Genre', 'Match %']
        html_table = result.style.set_table_attributes('class="song-table"').hide(axis='index').to_html()
        return self.display_user_input() + "<br>" +  html_table
    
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
    results = explorer.find_songs()
    return html_page.replace("$$GENRE_OPTIONS$$", get_genre_options()).replace("$$RESULTS$$", results)


'''
Missing
-It makes use of JavaScript in the front end and uses the localStorage of the web browser.
-It uses modern JavaScript (for example, let and const rather than var).
-It makes use of the writing to and reading from the same file feature.
-It is styled using CSS.
-It lets the user enter a value in a text box at some point. This value should be received and processed by your back end Python code.
'''