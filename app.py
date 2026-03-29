import streamlit as st
import pandas as pd

st.set_page_config(page_title="Smart EV Tracker", page_icon="🛵", layout="wide")

ev_data = {
    "Model": ["Bounce Infinity E1", "TVS iQube", "Bajaj Chetak", "Ather 450X", "Ola S1 Pro", "Hero Vida V1"],
    "Price (INR)": [79000, 123000, 122000, 138000, 147000, 145000],
    "Real Range (km)": [85, 100, 90, 105, 143, 110],
    "Top Speed (kmph)": [65, 78, 73, 90, 120, 80],
    "Charging Time (Hrs)": [4.0, 4.5, 4.0, 5.5, 6.5, 6.0]
}
df = pd.DataFrame(ev_data)

st.title("🛵 Smart EV Tracker & Recommender")
st.markdown("Filter the current electric two-wheeler market based on your exact constraints.")

col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("Search Filters")
    max_budget = st.slider("Maximum Budget (₹)", min_value=50000, max_value=160000, step=5000, value=90000)
    min_range = st.slider("Minimum Range Required (km)", min_value=50, max_value=150, step=5, value=75)

with col2:
    st.subheader("Recommended Models")
    filtered_df = df[(df["Price (INR)"] <= max_budget) & (df["Real Range (km)"] >= min_range)]
    filtered_df = filtered_df.sort_values(by="Price (INR)")
    
    if filtered_df.empty:
        st.warning("No EVs match your criteria. Try adjusting the sliders!")
    else:
        st.dataframe(filtered_df, use_container_width=True, hide_index=True)
