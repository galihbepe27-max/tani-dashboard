import time
import streamlit as st
import random
import pandas as pd

# ===============================
# SETUP
# ===============================

st.set_page_config(page_title="T.A.N.I Dashboard", layout="wide")

st.title("🌱 T.A.N.I GREENHOUSE CONTROLLER")
st.subheader("Realtime Monitoring System (IoT Simulation)")

# ===============================
# INIT DATA STORAGE
# ===============================

if "data" not in st.session_state:
    st.session_state.data = []

# ===============================
# ADD REALTIME DUMMY DATA
# ===============================

new_data = {
    "suhu": random.randint(25, 40),
    "tanah": random.randint(10, 90),
    "cahaya": random.randint(200, 1000),
    "air": random.randint(10, 100),
}

st.session_state.data.append(new_data)

# simpan 15 data terakhir
st.session_state.data = st.session_state.data[-15:]

df = pd.DataFrame(st.session_state.data)

latest = st.session_state.data[-1]

# ===============================
# STATUS LOGIC
# ===============================

kipas = latest["suhu"] > 35
pompa = latest["tanah"] < 35
lampu = latest["cahaya"] < 500
air_warning = latest["air"] < 25

# ===============================
# WARNING COLOR FUNCTION
# ===============================

def status_text(condition):
    return "🔴 WARNING" if condition else "🟢 NORMAL"

# ===============================
# METRICS
# ===============================

col1, col2, col3, col4 = st.columns(4)

col1.metric("Suhu (°C)", latest["suhu"], status_text(latest["suhu"] > 35))
col2.metric("Tanah (%)", latest["tanah"], status_text(latest["tanah"] < 35))
col3.metric("Cahaya (Lux)", latest["cahaya"], status_text(latest["cahaya"] < 500))
col4.metric("Air (%)", latest["air"], status_text(latest["air"] < 25))

st.write("---")

# ===============================
# REALTIME GRAPH
# ===============================

st.subheader("📊 Grafik Realtime Sensor")

st.line_chart(df)

st.write("---")

# ===============================
# STATUS PANEL
# ===============================

st.subheader("⚙️ Status Sistem")

st.markdown(f"""
- Kipas : {"🔴 ON" if kipas else "🟢 OFF"}
- Pompa : {"🔴 ON" if pompa else "🟢 OFF"}
- Lampu : {"🔴 ON" if lampu else "🟢 OFF"}
- Air Tank : {"🔴 LOW" if air_warning else "🟢 NORMAL"}
""")

# ===============================
# CONTROL BUTTON
# ===============================

st.subheader("🎛 Kontrol Manual")

if st.button("Refresh Data"):
    st.rerun()

if st.button("Pompa Manual"):
    st.success("Pompa diaktifkan manual")

if st.button("Kipas Manual"):
    st.success("Kipas diaktifkan manual")

if st.button("Lampu Manual"):
    st.success("Lampu diaktifkan manual")
    # AUTO REFRESH TIAP 5 DETIK
time.sleep(5)
st.rerun()
