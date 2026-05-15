

import streamlit as st
import pandas as pd



pr_st=pd.read_csv("https://raw.githubusercontent.com/mwaskom/seaborn-data/master/taxis.csv")

st.title("Bienvenue sur le site de web de mohamed")

st.text("Indiquez votre arrondissement de récuperation")
arrondissement = st.selectbox(
    "Arrondisssement",
    pr_st["pickup_borough"].fillna("inconnu").unique()
)

st.text(f'"Tu as choisis : {arrondissement} "')

images = {

"Manhattan" : "https://www.zillowstatic.com/bedrock/app/uploads/sites/26/what-county-is-manhattan-in-midtown-manhattan-looking-uptown-michael-leeGettyImages-52c7b3.jpg",
"Bronx":     "https://media.cnewyork.net/resize/uploads/2023/04/bronx-grand-concourse.jpg?format=auto",
"Queens" : "https://cdn.sanity.io/images/nxpteyfv/goguides/2527e33ad72a25392869f5c7b7a4a38417ea6ffe-1600x1066.jpg",
"Brooklyn" : "https://www.newyorkwelcome.net/kimg/1200/view-from-brooklyn-heights.jpg",
"inconnu" :     "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRBUqt5lgnX9bbC1yO3VKhnl8Ys4-s6ArreHw&s"


}

if arrondissement in images:
    st.image(images[arrondissement], caption=arrondissement)