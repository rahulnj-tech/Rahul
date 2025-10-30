"""
Streamlit Asset Allocation Viewer

Save this file as `streamlit_asset_allocation_app.py` and run:
    streamlit run streamlit_asset_allocation_app.py

Features:
- Displays the provided asset allocation table
- Editable table using Streamlit's experimental data editor
- Pie chart visualization of a simple allocation (user-editable 'Allocation' column)
- Download CSV button to export the table for GitHub or other uses
- Simple instructions for uploading the file to GitHub (in the sidebar)

Dependencies:
- streamlit
- pandas
- matplotlib

Install with:
    pip install streamlit pandas matplotlib

"""

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from io import StringIO

st.set_page_config(page_title="Asset Allocation Explorer", layout="wide")

# --- Initial data: you can edit these values in the app ---
DATA = {
    "Asset Class": [
        "Savings Account", "Liquid Funds", "Bank FD", "Govt Bonds", "Post Office Schemes",
        "Debt Mutual Funds", "Corporate Bonds", "Senior Citizen Scheme (SCSS)", "Monthly Income Plans (MIP)",
        "Annuities", "Gold ETF", "Large-Cap Equity MF", "Balanced Advantage MF", "REITs", "Blue-chip Equity"
    ],
    "Logic": [
        "Immediate liquidity & emergency buffer", "Parking emergency / idle money", "Guaranteed fixed return",
        "Sovereign safety + guaranteed interest", "Government-backed savings", "Low-volatility income",
        "Higher stable interest", "Stable retirement income", "Regular payout focus", "Assured lifetime income",
        "Inflation hedge", "Stable compounding", "Dynamic allocation safety", "Rental-based income", "Dividends & safety"
    ],
    "Time Horizon": [
        "0–12 months", "0–6 months", "1–5 yrs", "3–10 yrs", "1–5 yrs", "1–3 yrs", "2–7 yrs", "5 yrs", "1–5 yrs",
        "Long-term", "3–10 yrs", "5+ yrs", "3–5 yrs", "3–7 yrs", "5+ yrs"
    ],
    "Risk": [
        "Very Low", "Very Low", "Low", "Very Low", "Very Low", "Low", "Low–Med", "Very Low", "Low",
        "Low", "Low", "Medium", "Medium", "Medium", "Medium"
    ],
    "Reward": [
        "3–4%", "3–5%", "5–7%", "6–7%", "6–8%", "6–8%", "7–9%", "7–8%", "6–8%", "5–7%", "7–10%", "10–12%", "9–11%", "8–12%", "10–12%"
    ],
    # Add a numeric 'Allocation' column (percent) for visualization. Users can edit these numbers.
    "Allocation (%)": [15, 5, 20, 10, 5, 5, 5, 2, 6, 2, 5, 10, 5, 3, 7]
}

@st.cache_data
def load_dataframe():
    return pd.DataFrame(DATA)

df = load_dataframe()

# --- Layout ---
st.title("Asset Allocation Explorer")
col1, col2 = st.columns([2, 1])

with col1:
    st.header("Allocation Table")
    st.write("Edit the table directly. Change the `Allocation (%)` values to update the pie chart.")

    # Experimental editable table
    edited_df = st.experimental_data_editor(df, num_rows="fixed")

    st.markdown("**Expected fund-level return for this profile:** 7% – 9% CAGR")

    # Provide CSV download
    csv = edited_df.to_csv(index=False)
    st.download_button("Download table as CSV", csv, file_name="asset_allocation.csv", mime="text/csv")

with col2:
    st.header("Pie Chart (Allocation)")
    st.write("Pie chart is generated from the 'Allocation (%)' column of the editable table.")

    # Ensure allocations sum to something meaningful; if zero, avoid crash
    alloc_series = edited_df.get('Allocation (%)')
    if alloc_series is None:
        st.error("The dataframe must contain an 'Allocation (%)' column for the pie chart.")
    else:
        alloc_numeric = pd.to_numeric(alloc_series, errors='coerce').fillna(0)
        total_alloc = alloc_numeric.sum()
        if total_alloc == 0:
            st.warning("Sum of allocations is 0. Please enter positive numbers in 'Allocation (%)' to visualize the pie chart.")
        else:
            # Normalize allocations to percentages of the entered total (so user can enter any scale)
            sizes = alloc_numeric / total_alloc * 100
            labels = edited_df['Asset Class']

            fig, ax = plt.subplots(figsize=(5,5))
            wedges, texts, autotexts = ax.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=140)
            ax.axis('equal')
            st.pyplot(fig)

# --- Image: optional upload (you provided an image in the original ask) ---
st.sidebar.header("Quick Help & GitHub Steps")
st.sidebar.markdown("1. To run locally: `streamlit run streamlit_asset_allocation_app.py`\n2. To push to GitHub: create a new repo, add this file, then `git add`, `git commit`, `git push`.\n3. Add a requirements.txt with `streamlit`, `pandas`, `matplotlib`.\n4. (Optional) Use Streamlit Cloud to deploy your app directly from the GitHub repo.")

uploaded_file = st.sidebar.file_uploader("Upload an asset image (optional)", type=["png", "jpg", "jpeg"]) 
if uploaded_file is not None:
    st.sidebar.image(uploaded_file, caption="Uploaded image", use_column_width=True)

# --- Footer: small notes ---
st.markdown("---")
st.markdown("*This simple app is a starting point. You can extend it by adding interactive filters, grouping by risk buckets, or connecting to a back-end that pulls live fund returns.*")

# Save edited table to a file in the working directory (so users can commit it to GitHub if running locally)
if st.button("Save edited table to local CSV file (only works when running locally)"):
    out_path = "asset_allocation_edited.csv"
    edited_df.to_csv(out_path, index=False)
    st.success(f"Saved edited table to {out_path}")
