// Get slider elements and their corresponding output display elements
const danceabilitySlider = document.getElementById("danceability");
const energySlider = document.getElementById("energy");
const instrumentalnessSlider = document.getElementById("instrumentalness");
const valenceSlider = document.getElementById("valence");

const danceabilityOutput = document.getElementById("show_danceability");
const energyOutput = document.getElementById("show_energy");
const instrumentalnessOutput = document.getElementById("show_instrumentalness");
const valenceOutput = document.getElementById("show_valence");

// Set up all event listeners for sliders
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