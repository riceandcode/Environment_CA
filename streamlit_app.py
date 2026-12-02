import streamlit as st

st.set_page_config(page_title="EcoLab", page_icon="🌱")
st.title("EcoLab — Waste Audit")
st.caption("Educational calculator using your own sample measurements.")

categories = ["Plastic", "Paper", "Metal", "Organic", "Other"]
weights = {}
for category in categories:
    weights[category] = st.number_input(
        f"{category} waste (kg)", min_value=0.0, step=0.1
    )

total = sum(weights.values())
st.metric("Total recorded waste", f"{total:.2f} kg")
if total > 0:
    st.bar_chart(weights)
    st.write("Share by category")
    for category, weight in weights.items():
        st.write(f"{category}: {100 * weight / total:.1f}%")
else:
    st.info("Enter a positive weight to display the waste breakdown.")

st.caption("This tool summarizes measurements, not verified recycling or emissions outcomes.")
