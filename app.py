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
        result['match'] = ((2.0 - closest_distances) / 2.0 * 100).round(2)
        result.columns = ['Song', 'Artist', 'Genre', 'Match %']
        html_table = result.style.set_table_attributes('class="song-table"').hide(axis='index').to_html()
        return self.display_user_input() + "<br>" +  html_table
    
    # Save user settings to a CSV file with this structure: 
    # danceability,energy,instrumentalness,valence,genre,name
    # where 'name' is the user-defined name for the saved search. 
    # If a search with the same name exists, it is not saved again.
    def save_search(self, name):
        with open("saved_settings.csv", "r") as file:
            lines = file.readlines()        
        for line in lines:
            parts = line.strip().split(",")
            if len(parts) == 6 and parts[5] == name:
                return False
        search_line = str(self.danceability) + "," + str(self.energy) + "," + str(self.instrumentalness) + "," + str(self.valence) + "," + self.genre + "," + name + "\n"
        with open("saved_settings.csv", "a") as file:
            file.write(search_line)
        return True

    # Load saved searches and generate HTML buttons for them
    # where each button has the 'name' of the saved search chosen by the user
    def get_saved_searches(self):
        try:
            with open("saved_settings.csv", "r") as file:
                lines = file.readlines()            
            html = ""
            for line in lines:
                parts = line.strip().split(",")
                if len(parts) == 6:
                    name = parts[5]
                    html += '<form action="/load" method="get"><input type="hidden" name="name" value="' + name + '"><button type="submit">' + name + '</button></form> '
            return html
        except:
            return "<p>No saved searches yet.</p>"
    
explorer = SongExplorer(df)

def get_html(page_name):
    html_file = open("templates/" + page_name + ".html")
    content = html_file.read()
    html_file.close()
    return content

@app.route("/")
def home():
    html_page = get_html("index")
    saved_buttons = explorer.get_saved_searches()
    return html_page.replace("$$GENRE_OPTIONS$$", get_genre_options()).replace("$$RESULTS$$", "").replace("$$SAVED_BUTTONS$$", saved_buttons)

@app.route("/search")
def search():
    html_page = get_html("index")
    # Only update explorer if we have search parameters in the URL
    if "danceability_value" in flask.request.args:
        explorer.set_user_input(
            float(flask.request.args.get("danceability_value", 0.5)),
            float(flask.request.args.get("energy_value", 0.5)),
            float(flask.request.args.get("instrumentalness_value", 0.5)),
            float(flask.request.args.get("valence_value", 0.5)),
            flask.request.args.get("genre_value", "")
        )
    results = explorer.find_songs()
    saved_buttons = explorer.get_saved_searches()
    return html_page.replace("$$GENRE_OPTIONS$$", get_genre_options()).replace("$$RESULTS$$", results).replace("$$SAVED_BUTTONS$$", saved_buttons)

# Save the current search settings with a user-defined name
# It checkd if name is valid (not empty and not duplicate)
@app.route("/save")
def save():
    name = flask.request.args.get("name_value", "").strip()   
    if name:
        success = explorer.save_search(name)
        if not success:
            html_page = get_html("index")
            results = explorer.find_songs()
            saved_buttons = explorer.get_saved_searches()
            html_page = html_page.replace('</form>', '<br><small>Name already taken. Choose a different name.</small></form>')
            return html_page.replace("$$GENRE_OPTIONS$$", get_genre_options()).replace("$$RESULTS$$", results).replace("$$SAVED_BUTTONS$$", saved_buttons)
    return search()

# Load a saved search by the name provided by the user
# by looping through the csv file and finding the matching name and setting values
@app.route("/load")
def load():
    name = flask.request.args.get("name", "")       
    with open("saved_settings.csv", "r") as file:
        lines = file.readlines()        
    for line in lines:
        settings = line.strip().split(",")
        if settings[5] == name:
            explorer.set_user_input(
                float(settings[0]),
                float(settings[1]),
                float(settings[2]),
                float(settings[3]),
                settings[4]
            )
            break    
    html_page = get_html("index")
    results = explorer.find_songs()
    saved_buttons = explorer.get_saved_searches()
    return html_page.replace("$$GENRE_OPTIONS$$", get_genre_options()).replace("$$RESULTS$$", results).replace("$$SAVED_BUTTONS$$", saved_buttons)

'''
Missing
-It is styled using CSS.
'''