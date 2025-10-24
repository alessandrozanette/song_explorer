// Get slider elements plus genre selection
const danceabilitySlider = document.getElementById("danceability");
const energySlider = document.getElementById("energy");
const instrumentalnessSlider = document.getElementById("instrumentalness");
const valenceSlider = document.getElementById("valence");
const genreSelect = document.getElementById("genre");

// Get output display elements for each slider
const danceabilityOutput = document.getElementById("show_danceability");
const energyOutput = document.getElementById("show_energy");
const instrumentalnessOutput = document.getElementById("show_instrumentalness");
const valenceOutput = document.getElementById("show_valence");

// Get the form elements
const searchForm = document.getElementById('search_form');
const saveForm = document.getElementById('save_form');



// Function to save settings to localStorage
function saveSettings() {
    localStorage.setItem('danceability', danceabilitySlider.value);
    localStorage.setItem('energy', energySlider.value);
    localStorage.setItem('instrumentalness', instrumentalnessSlider.value);
    localStorage.setItem('valence', valenceSlider.value);
    localStorage.setItem('genre', genreSelect.value);
}

// Function to load settings from localStorage, check for existence and set values
function loadSettings() {
    const savedDanceability = localStorage.getItem('danceability');
    const savedEnergy = localStorage.getItem('energy');
    const savedInstrumentalness = localStorage.getItem('instrumentalness');
    const savedValence = localStorage.getItem('valence');
    const savedGenre = localStorage.getItem('genre');
    
    if (savedDanceability) {
        danceabilitySlider.value = savedDanceability;
        danceabilityOutput.innerHTML = savedDanceability;
    }
    
    if (savedEnergy) {
        energySlider.value = savedEnergy;
        energyOutput.innerHTML = savedEnergy;
    }
    
    if (savedInstrumentalness) {
        instrumentalnessSlider.value = savedInstrumentalness;
        instrumentalnessOutput.innerHTML = savedInstrumentalness;
    }
    
    if (savedValence) {
        valenceSlider.value = savedValence;
        valenceOutput.innerHTML = savedValence;
    }
    
    if (savedGenre) {
        genreSelect.value = savedGenre;
    }
}



// Update display values on slider input in real-time
danceabilitySlider.oninput = function() {
    danceabilityOutput.innerHTML = this.value;
}

energySlider.oninput = function() {
    energyOutput.innerHTML = this.value;
}

instrumentalnessSlider.oninput = function() {
    instrumentalnessOutput.innerHTML = this.value;
}

valenceSlider.oninput = function() {
    valenceOutput.innerHTML = this.value;
}



// Initialize all display values
danceabilityOutput.innerHTML = danceabilitySlider.value;
energyOutput.innerHTML = energySlider.value;
instrumentalnessOutput.innerHTML = instrumentalnessSlider.value;
valenceOutput.innerHTML = valenceSlider.value;



// Save settings when form is submitted
searchForm.onsubmit = function() {
    saveSettings();
}

// Save settings to localStorage when save form is submitted
saveForm.onsubmit = function() {
    saveSettings();
}

// Load saved settings when page starts
loadSettings();