




import streamlit as st
import pickle
import pandas as pd

df = pickle.load(open("tvshows.pkl","rb"))
similarity = pickle.load(open("similarity.pkl","rb"))

st.title("🎬 Netflix Recommendation System")

selected_show = st.selectbox(
    "Select a TV Show",
    df["name"].values
)

def recommend(show):

    index = df[df["name"] == show].index[0]

    distances = similarity[index]

    shows = sorted(list(enumerate(distances)),
                   reverse=True,
                   key=lambda x: x[1])[1:6]

    recommended = []

    for i in shows:
        recommended.append(df.iloc[i[0]]["name"])

    return recommended


if st.button("Recommend"):

    names = recommend(selected_show)

    for name in names:
        st.write(name)