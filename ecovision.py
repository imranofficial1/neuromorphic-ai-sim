import streamlit as st
import random, time

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="Neuromorphic Edge AI - Smart Agriculture",
    page_icon="🌾",
    layout="wide",
)

# --- CSS STYLES ---
st.markdown("""
<style>
body {
    background: linear-gradient(to bottom, #a8e6cf, #dcedc1, #f0f4c3);
    font-family: 'Poppins', sans-serif;
}
h1, h2, h3 {
    text-align: center;
    color: #1b5e20;
    font-weight: 700;
}
.block-container {
    padding-top: 1rem;
}
.metric-box {
    background: linear-gradient(135deg, #43a047, #8bc34a);
    padding: 20px;
    border-radius: 20px;
    text-align: center;
    color: white;
    box-shadow: 0 4px 15px rgba(0,0,0,0.3);
}
.metric-orange {
    background: linear-gradient(135deg, #ff9800, #ffb74d);
}
.metric-blue {
    background: linear-gradient(135deg, #039be5, #4fc3f7);
}
.metric-yellow {
    background: linear-gradient(135deg, #fdd835, #ffee58);
    color: #333;
}
.crop-card {
    background: linear-gradient(135deg, #a5d6a7, #c8e6c9);
    border: 2px solid #388e3c;
    border-radius: 15px;
    padding: 15px;
    text-align: center;
    font-weight: 600;
    color: #2e7d32;
    box-shadow: 0 3px 10px rgba(0,0,0,0.15);
}
.progress {
    height: 15px;
    background-color: #c8e6c9;
    border-radius: 10px;
    overflow: hidden;
    margin-top: 5px;
}
.bar {
    height: 100%;
    border-radius: 10px;
    background: linear-gradient(90deg, #2e7d32, #81c784);
}
footer {
    text-align: center;
    color: #33691e;
    font-size: 0.9rem;
    margin-top: 40px;
}
</style>
""", unsafe_allow_html=True)

# --- TITLE ---
st.markdown("<h1>🌾 Neuromorphic Edge AI for Smart Agriculture</h1>", unsafe_allow_html=True)
st.markdown("<h3>Real-time, Solar-Powered Crop Monitoring & Pest Detection</h3>", unsafe_allow_html=True)
st.divider()

# --- SIMULATION BUTTON ---
placeholder = st.empty()

if st.button("🚀 Start Live Simulation"):
    with placeholder.container():
        with st.spinner('Initializing Neuromorphic AI Engine... Please wait 🌱'):
            time.sleep(2)
        with st.spinner('Loading model weights and connecting IoT sensors... 🌿'):
            time.sleep(2)
        with st.spinner('Activating solar-powered edge device... ☀️'):
            time.sleep(2)
        st.success("✅ Simulation Ready! Starting real-time monitoring...")

    # --- LIVE SIMULATION SECTION ---
    st.subheader("📊 Live Simulation Dashboard")
    col1, col2, col3, col4 = st.columns(4)

    console = st.empty()
    logs = []

    # --- Crop List ---
    crops = [
        "Tomato", "Brinjal", "Banana", "Mango",
        "Chili", "Carrot", "Coconut", "Paddy"
    ]

    crop_grid = st.container()

    # --- SIMULATION LOOP ---
    for _ in range(30):  # runs ~30 cycles (you can make it longer)
        crop_health = round(80 + random.random() * 20, 1)
        power_usage = round(10 + random.random() * 5, 2)
        accuracy = round(87 + random.random() * 3, 2)
        solar_status = "Charging ☀️" if random.random() > 0.5 else "Discharging ⚡"

        # Display Metrics
        col1.markdown(f"<div class='metric-box'><h3>Crop Health</h3><h2>{crop_health}%</h2></div>", unsafe_allow_html=True)
        col2.markdown(f"<div class='metric-box metric-orange'><h3>Power Usage</h3><h2>{power_usage} W</h2></div>", unsafe_allow_html=True)
        col3.markdown(f"<div class='metric-box metric-blue'><h3>AI Accuracy</h3><h2>{accuracy}%</h2></div>", unsafe_allow_html=True)
        col4.markdown(f"<div class='metric-box metric-yellow'><h3>Solar Status</h3><h2>{solar_status}</h2></div>", unsafe_allow_html=True)

        logs.append(f"> Sensor data updated — AI processed event-driven signals (cycle {_+1})")
        console.markdown("<br>".join(logs[-6:]), unsafe_allow_html=True)

        # --- Crop Health Grid ---
        cols = crop_grid.columns(4)
        for i, crop in enumerate(crops):
            health = round(70 + random.random() * 30, 1)
            if health > 90:
                status = "Healthy 🌿"
                color = "#2e7d32"
            elif health > 75:
                status = "Needs Water 💧"
                color = "#ff9800"
            else:
                status = "Pest Alert 🐛"
                color = "#d32f2f"

            bar_width = f"{health}%"
            cols[i % 4].markdown(f"""
            <div class="crop-card">
                <h4>{crop}</h4>
                <p style="font-size:1.5rem; color:{color};">{health}%</p>
                <div class="progress"><div class="bar" style="width:{bar_width}; background:{color};"></div></div>
                <small>Status: {status}</small>
            </div>
            """, unsafe_allow_html=True)

        time.sleep(2)
    st.success("✅ Simulation completed successfully!")
else:
    st.info("Click the button above to start your live Neuromorphic AI farm simulation 🌿")

# --- FOOTER ---
st.markdown("<footer>© 2025 Mohammed Imran K — Neuromorphic Edge AI for Sustainable Agriculture 🌻</footer>", unsafe_allow_html=True)
