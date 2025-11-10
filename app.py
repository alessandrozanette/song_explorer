# TCC Final Project - Song Explorer Web App by Alessandro Zanette
# app.py - Flask application file

# import necessary libraries
import flask
import pandas as pd
import numpy as np

# Initialize the Flask app
app = flask.Flask("app")

# Load the dataset
df = pd.read_csv("data/data.csv")

# Read and return the HTML content of a page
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

# Render the main page with dynamic content
def render_page(results="", saved_buttons=None, message=""):
    if saved_buttons is None:
        saved_buttons = explorer.get_saved_searches()   
    html_page = get_html("index")
    html_page = html_page.replace("$$GENRE_OPTIONS$$", get_genre_options())
    html_page = html_page.replace("$$RESULTS$$", results)
    html_page = html_page.replace("$$SAVED_BUTTONS$$", saved_buttons)
    html_page = html_page.replace("$$MESSAGE$$", message)
    return html_page


# App core functionality
class SongExplorer:
    # Data and parameters intialization
    def __init__(self, df):
        self.df = df
        self.danceability = 0.5
        self.energy = 0.5
        self.instrumentalness = 0.5
        self.valence = 0.5
        self.genre = ""
    
    # Set user input values from the web form
    def set_user_input(self, danceability, energy, instrumentalness, valence, genre):
        self.danceability = danceability
        self.energy = energy
        self.instrumentalness = instrumentalness
        self.valence = valence
        self.genre = genre
    
    # Display user input criteria as HTML
    # Converts 0.0-1.0 scale to 0-100
    def display_user_input(self):
        display_dance = int(self.danceability * 100)
        display_energy = int(self.energy * 100)
        display_inst = int(self.instrumentalness * 100)
        display_valence = int(self.valence * 100)
        return "<div class='user-input'><h3>Your Search Criteria:</h3><p>Danceability: " + str(display_dance) + " | Energy: " + str(display_energy) + " | Instrumentalness: " + str(display_inst) + " | Mood: " + str(display_valence) + " | Genre: " + (self.genre if self.genre else 'All genres') + "</p></div>"
        
    # Find songs matching user input using Euclidean distance and return results as an HTML table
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
        result['match'] = ((2.0 - closest_distances) / 2.0 * 100).round(2).astype(str) + '%'
        result.columns = ['Song', 'Artist', 'Genre', 'Match']
        html_table = result.style.set_table_attributes('class="song-table"').hide(axis='index').to_html()
        return self.display_user_input() + "<br>" +  html_table
    
    # Save user settings to a CSV file with this structure: danceability,energy,instrumentalness,valence,genre,name
    # 'name' is the user-defined name for the saved search. 
    # If a search with the same name exists, it is not saved again.
    def save_search(self, name):
        with open("data/saved_settings.csv", "r") as file:
            lines = file.readlines()        
        for line in lines:
            parts = line.strip().split(",")
            if len(parts) == 6 and parts[5] == name:
                return False
        search_line = str(self.danceability) + "," + str(self.energy) + "," + str(self.instrumentalness) + "," + str(self.valence) + "," + self.genre + "," + name + "\n"
        with open("data/saved_settings.csv", "a") as file:
            file.write(search_line)
        return True

    # Read saved searches from csv and generate HTML buttons for them
    # each button uses a hidden input to pass the name to the /load route
    def get_saved_searches(self):
        try:
            with open("data/saved_settings.csv", "r") as file:
                lines = file.readlines()            
            html = ""
            for line in lines:
                parts = line.strip().split(",")
                if len(parts) == 6:
                    name = parts[5]
                    html += '<form action="/load#results"><input type="hidden" name="name" value="' + name + '"><button type="submit">' + name + '</button></form> '
            return html
        except:
            return "<p>No saved searches yet.</p>"


# Initialize the SongExplorer class with the dataset    
explorer = SongExplorer(df)


# Route to render the home page
@app.route("/")
def home():
    return render_page()

# Route to render the about page
@app.route("/about")
def about():
    return get_html("about")

# Search for songs based on user input and display results
# Converts slider values from 0-100 to 0.0-1.0 scale
@app.route("/search")
def search():
    if "danceability_value" in flask.request.args:
        explorer.set_user_input(
            float(flask.request.args.get("danceability_value", 50)) / 100,
            float(flask.request.args.get("energy_value", 50)) / 100,
            float(flask.request.args.get("instrumentalness_value", 50)) / 100,
            float(flask.request.args.get("valence_value", 50)) / 100,
            flask.request.args.get("genre_value", "")
        )
    results = explorer.find_songs()
    return render_page(results=results)

# Save the current search settings with a user-defined name
# It checks if name is valid before saving (not empty and not duplicate)
# If duplicate, it shows an error message, otherwise confirms successful save
@app.route("/save")
def save():
    name = flask.request.args.get("name_value", "").strip()   
    if name:
        if len(name) > 30:
            results = explorer.find_songs()
            return render_page(results=results, message='<small style="color: red;">Name too long. Please use 30 characters or less.</small>')
        if "," in name:
            results = explorer.find_songs()
            return render_page(results=results, message='<small style="color: red;">Name invalid. Please do not include commas.</small>')
        success = explorer.save_search(name)
        if not success:
            results = explorer.find_songs()
            return render_page(results=results, message='<small style="color: red;">Name already in use. Please choose a different name.</small>')
        else:
            results = explorer.find_songs()
            return render_page(results=results, message='<small style="color: green;">Search saved successfully!</small>')
    return render_page()

# Load a saved search by the name provided by the user and display results
# by looping through the csv file and finding the matching name and setting values
@app.route("/load")
def load():
    name = flask.request.args.get("name", "")       
    with open("data/saved_settings.csv", "r") as file:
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
    results = explorer.find_songs()
    return render_page(results=results)