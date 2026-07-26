import streamlit as st
import time

# Page Setup
st.set_page_config(
    page_title="NurseCare - Stress Companion",
    page_icon="🩺",
    layout="centered"
)

# Header Section
st.title("🩺 NurseCare: Shift Stress Companion")
st.caption("A quick, confidential space for nursing staff to check in, reset, and decompress.")

# Sidebar Navigation
st.sidebar.header("Navigation")
menu = st.sidebar.radio(
    "Select a Tool:",
    [
        "📊 Quick Stress Check-In",
        "🫁 1-Minute Reset",
        "📝 Shift Reflection Journal",
        "💡 Micro-Self-Care Tips"
    ]
)

st.divider()

# --- FEATURE 1: STRESS CHECK-IN ---
if menu == "📊 Quick Stress Check-In":
    st.header("📊 Quick Shift Check-In")
    st.write("Take 30 seconds to gauge your current physical and emotional state.")
    
    stress_level = st.slider("Rate your current stress level (1 = Calm, 10 = Overwhelmed):", 1, 10, 5)
    
    if stress_level <= 3:
        st.success("🟢 **Low Stress:** You are in a balanced zone! Remember to keep hydrated and keep up your pace.")
    elif stress_level <= 6:
        st.warning("🟡 **Moderate Stress:** You are carrying tension. Consider taking a 1-minute breathing reset before your next patient handoff.")
    else:
        st.error("🔴 **High Stress / Overwhelm:** High strain detected. If safe, step away for 60 seconds, take 3 deep breaths, or ask a teammate to cover you briefly.")

    energy = st.radio("How is your physical energy right now?", ["High Energy", "Moderate", "Running on Empty"], horizontal=True)
    
    if st.button("Log Check-In"):
        st.balloons()
        st.info(f"Check-In Saved: Stress Level **{stress_level}/10** | Energy: **{energy}**. Take care of yourself today!")

# --- FEATURE 2: BREATHING RESET ---
elif menu == "🫁 1-Minute Reset":
    st.header("🫁 1-Minute Box Breathing Reset")
    st.write("Box breathing lowers your heart rate and resets your nervous system during busy shifts.")
    
    if st.button("Start 1-Minute Guided Breath"):
        status = st.empty()
        progress = st.progress(0)
        
        # 3 cycles of 16 seconds = ~48 seconds total
        for cycle in range(3):
            # Inhale
            status.subheader("🫁 **Inhale slowly...** (4s)")
            time.sleep(4)
            
            # Hold
            status.subheader("⏸️ **Hold...** (4s)")
            time.sleep(4)

            # Exhale
            status.subheader("💨 **Exhale slowly...** (4s)")
            time.sleep(4)

            # Hold empty
            status.subheader("⏸️ **Hold...** (4s)")
            time.sleep(4)
                
            progress.progress((cycle + 1) / 3)
            
        status.subheader("✨ **Finished!** Notice how your body feels now compared to 1 minute ago.")

# --- FEATURE 3: SHIFT JOURNAL ---
elif menu == "📝 Shift Reflection Journal":
    st.header("📝 Shift Decompression")
    st.write("Leave shift tension at the hospital door. Reflect briefly before heading home.")
    
    win = st.text_area("1 small win or moment of gratitude today:")
    heavy = st.text_area("1 thing that felt heavy or hard to handle:")
    mantra = st.text_area("Closing reminder for yourself (e.g., 'I gave my best care today'):")
    
    if st.button("Finish Shift & Log"):
        st.success("Journal saved! You carried care to others today—now give that same care to yourself as you head home.")

# --- FEATURE 4: SELF-CARE TIPS ---
elif menu == "💡 Micro-Self-Care Tips":
    st.header("💡 Practical Micro-Self-Care for Nurses")
    
    st.markdown("""
    * 💧 **Hydration Anchor:** Drink water every time you sanitize your hands or finish charting a unit.
    * 🦶 **Feet on the Floor:** When feeling overloaded, pause for 5 seconds and press both feet firmly into the ground to anchor yourself.
    * 🚪 **The Doorway Transition:** When leaving the unit at the end of the shift, pause at the door and mentally drop work responsibilities before walking through.
    * 🤝 **Peer Support:** Ask a teammate *"How are you holding up?"*—checking in on peers helps build collective resilience.
    """)