# MY FINAL PROJECT - Song Explorer
Song Explorer is a music discovery tool that helps you find songs based on specific audio features.

- What does it do?  
  You can search for songs that match your criteria, save your favorite searches, and quickly reload them later for convenient music discovery.

- What is the "new feature" which you have implemented that we haven't seen before?  
  I used data analysis and manipulation techniques to handle a dataset of songs and perform calculations to match them with user preferences.

## Prerequisites
Did you add any additional modules that someone needs to install (for instance anything in Python that you `pip install-ed`)?
Pandas, NumPy

## Project Checklist
- [x] It is available on GitHub.
- [x] It uses the Flask web framework.
- [x] It uses at least one module from the Python Standard Library other than the random module.
  Please provide the name of the module you are using in your app.
  - Module name: Pandas, Numpy
- [x] It contains at least one class written by you that has both properties and methods. It uses `__init__()` to let the class initialize the object's attributes (note that  `__init__()` doesn't count as a method). This includes instantiating the class and using the methods in your app. Please provide below the file name and the line number(s) of at least one example of a class definition in your code as well as the names of two properties and two methods.
  - File name for the class definition: app.py
  - Line number(s) for the class definition: 42-111
  - Name of the properties: danceability, energy, instrumentalness, valence, genre
  - Name of the methods: set_user_input, display_user_input, find_songs, save_search, get_saved_searches
  - File name and line numbers where the methods are used:
    - set_user_input: app.py 132, 168
    - display_user_input: app.py 80
    - find_songs: app.py 139, 150, 154, 176
    - save_search: app.py 152
    - get_saved_searches: app.py 33
- [x] It makes use of JavaScript in the front end and uses the localStorage of the web browser. Please provide the file name and line number(s) where the localStorage is used. 
  - file: static/script.js; lines 20-36 + 89-100
- [x] It uses modern JavaScript (for example, let and const rather than var).
- [x] It makes use of the reading and writing to the same file feature.
  - file: data/saved_settings.csv
- [x] It contains conditional statements. Please provide below the file name and the line number(s) of at least
  one example of a conditional statement in your code.
  - File name: app.py
  - Line number(s): 67-70
- [x] It contains loops. Please provide below the file name and the line number(s) of at least
  one example of a loop in your code.
  - File name: app.py
  - Line number(s): 26-27
- [x] It lets the user enter a value in a text box at some point.
  This value is received and processed by your back end Python code.
- [x] It doesn't generate any error message even if the user enters a wrong input.
- [x] It is styled using your own CSS.
- [x] The code follows the code and style conventions as introduced in the course, is fully documented using comments and doesn't contain unused or experimental code. 
  In particular, the code should not use `print()` or `console.log()` for any information the app user should see. Instead, all user feedback needs to be visible in the browser.  
- [x] All exercises have been completed as per the requirements and pushed to the respective GitHub repository.

## **Academic Integrity and Learning Statement**

By submitting my work, I confirm that:

- The code, analysis, and documentation in this notebook are my own work and reflect my own understanding.
- I am prepared to explain all code and analysis included in this submission.


If I used assistance (e.g., AI tools, tutors, or other resources), I have:

- Clearly documented where and how external tools or resources were used in my solution.
- Included a copy of the interaction (e.g., AI conversation or tutoring notes) in an appendix. (please check [View Appendix](appendix.txt))

I acknowledge that:

- I may be asked to explain any part of my code or analysis during evaluation.
- Misrepresenting assisted work as my own constitutes academic dishonesty and undermines my learning.

---

## Dataset information:

**Source:** [Spotify Tracks Dataset on Kaggle](https://www.kaggle.com/datasets/maharshipandya/-spotify-tracks-dataset/data)  
**License:** Open Data Commons Open Database License (ODbL) v1.0