import streamlit as st

st.title("🌸Voting Prime Minister India✋")

col1, col2 = st.columns(2)

with col1:
    st.header("🌸Mr. Narender Modi")
    st.image(
        "https://c.ndtvimg.com/2019-03/fghu355k_narendra-modi-kalaburagi-karnataka-rally-pti_625x300_06_March_19.jpg",
        width=200)
    vote_1 = st.button("🌸Narendra Modi")
with col2:
    st.header("✋Mr . Rahul Gandhi")
    st.image(
        "https://media.newindianexpress.com/newindianexpress/2024-08-14/ln3pdupp/Rahul%20Gandhi.jpg?w=1200&h=675&auto=format%2Ccompress&fit=max&enlarge=true",
        width=220)
    vote_2 = st.button("✋Rahul Gandi")

if vote_1:
    st.success("Thanks for voting MR. Narendra Modi")

elif vote_2:
    st.success("thanks for voting MR. Rahul Gandi")

name = st.sidebar.text_input("enter your name")
city = st.sidebar.text_input("enter city name")
pm = st.sidebar.selectbox("Choose your prime minister", ["MR. Narender Modi", "MR . Rahul Gandhi"])
reason = st.sidebar.text_input("Reason why select this Prime minister")

st.write(f"Thanks {name} belong to {city} city you select {pm}.")
st.write(f"reason for selecting -> {reason}")

with st.expander("It is important for everyone to vote because :-"):
    st.write("""
    1. You are a citizen of this country.
    2. So you have the right to choose your PM.
    """)

