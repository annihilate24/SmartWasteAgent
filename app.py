
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Smart Waste Agent",
    page_icon="♻️"
)

# Application title
st.title("♻️ Smart Waste Collection Agent")
st.caption("Your smart waste monitoring assistant.")

# Store dustbin details
if "bins" not in st.session_state:
    st.session_state.bins = {}

bins = st.session_state.bins

st.divider()

# Add dustbin
st.subheader("Add / Update Dustbin")

name = st.text_input("Enter dustbin name")

level = st.number_input(
    "Enter fill percentage",
    min_value=0,
    max_value=100,
    value=0
)

if st.button("Check Dustbin"):

    if name.strip() == "":
        st.warning("Please enter a dustbin name.")

    else:

        bins[name] = level

        if level >= 80:
            st.error("Dustbin is almost full! Collection required.")

        elif level >= 50:
            st.warning("Dustbin is filling up. Monitor this dustbin.")

        else:
            st.success("Dustbin has sufficient space.")

st.divider()

# Display all dustbins
st.subheader("All Dustbins")

if len(bins) == 0:

    st.info("No dustbin records available.")

else:

    for name, level in bins.items():

        st.write(name, "-", str(level) + "%")

        st.progress(level)

        if level >= 80:
            st.error("Collection Required")

        elif level >= 50:
            st.warning("Monitor Bin")

        else:
            st.success("Sufficient Space")

st.divider()

# Collection list
st.subheader("Dustbins Requiring Collection")

found = False

for name, level in bins.items():

    if level >= 80:
        st.write("-", name, "-", str(level) + "%")
        found = True

if found == False:
    st.info("No dustbins require collection.")

# Exit / clear records
if st.button("Clear All Records"):
    st.session_state.bins = {}
    st.rerun()
