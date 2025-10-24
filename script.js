const startButton = document.getElementById("startSim");
const loadingScreen = document.getElementById("loadingScreen");
const simSection = document.querySelector(".simulation");
const consoleOutput = document.getElementById("consoleOutput");
const cropHealth = document.getElementById("cropHealth");
const powerUsage = document.getElementById("powerUsage");
const accuracy = document.getElementById("accuracy");
const solarStatus = document.getElementById("solarStatus");

function log(msg) {
  consoleOutput.innerHTML += "> " + msg + "<br>";
  consoleOutput.scrollTop = consoleOutput.scrollHeight;
}

startButton.addEventListener("click", () => {
  document.querySelector(".hero").style.display = "none";
  loadingScreen.style.display = "block";

  // Simulate waiting/loading state
  setTimeout(() => {
    loadingScreen.querySelector("p").textContent = "Loading AI model weights... 🌿";
  }, 2000);
  setTimeout(() => {
    loadingScreen.querySelector("p").textContent = "Activating solar-powered edge device... ☀️";
  }, 4000);
  setTimeout(() => {
    loadingScreen.querySelector("p").textContent = "Preparing real-time data stream... 🌾";
  }, 6000);

  // Show dashboard after 8 seconds
  setTimeout(() => {
    loadingScreen.style.display = "none";
    simSection.classList.remove("hidden");
    runSimulation();
  }, 8000);
});

function runSimulation() {
  log("Neuromorphic AI successfully deployed on edge device...");
  log("Connecting sensors and solar module...");
  log("Real-time monitoring initiated ✅");

  // Update overall metrics
  setInterval(() => {
    cropHealth.textContent = (80 + Math.random() * 20).toFixed(1) + "%";
    powerUsage.textContent = (10 + Math.random() * 5).toFixed(2) + " W";
    accuracy.textContent = (87 + Math.random() * 3).toFixed(2) + "%";
    solarStatus.textContent = Math.random() > 0.5 ? "Charging ☀️" : "Discharging ⚡";
    log("Sensor data updated: AI processed event-driven signals...");
  }, 2000);

  // Update individual crops
  const crops = document.querySelectorAll(".cropCard");
  setInterval(() => {
    crops.forEach(card => {
      const health = (70 + Math.random() * 30).toFixed(1);
      const statusEl = card.querySelector("small");
      const healthEl = card.querySelector(".health");
      healthEl.textContent = health + "%";

      let status = "";
      if (health > 90) status = "Healthy 🌿";
      else if (health > 75) status = "Needs Water 💧";
      else status = "Pest Alert 🐛";

      statusEl.textContent = "Status: " + status;
    });
  }, 2500);
}
