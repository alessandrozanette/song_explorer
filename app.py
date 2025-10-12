# TCC Final Project

import flask

app = flask.Flask("app")

def get_html(page_name):
    html_file = open("templates/" + page_name + ".html")
    content = html_file.read()
    html_file.close()
    return content

@app.route("/")
def home():
    return get_html("index")

@app.route("/search")
def search():
    html_page = get_html("index")

    # Get values from the sliders
    danceability = float(flask.request.args.get("danceability_value", 0.5))
    energy = float(flask.request.args.get("energy_value", 0.5))
    instrumentalness = float(flask.request.args.get("instrumentalness_value", 0.5))
    valence = float(flask.request.args.get("valence_value", 0.5))

    # Print the values in $$RESULTS$$
    results = "<p>Danceability: " + str(danceability) + "</p>"
    results += "<p>Energy: " + str(energy) + "</p>"
    results += "<p>Instrumentalness: " + str(instrumentalness) + "</p>"
    results += "<p>Valence: " + str(valence) + "</p>"

    return html_page.replace("$$RESULTS$$", results)