import pandas as pd
import streamlit as st

@st.cache_data()
def load_data():
    data = pd.read_csv("marksheet.csv")
    return data

data = load_data()

sections = ["All"] + sorted(data["Section"].unique().tolist())
genders = ["All"] + data["Gender"].unique().tolist()
print(sections)

selected_section = st.sidebar.selectbox("Section", sections)
selected_gender = st.sidebar.selectbox("Gender", genders)
filtered_data = data.copy()
if selected_section != "All":
    filtered_data = data.loc[data["Section"] == selected_section]
if selected_gender != "All":
    filtered_data = filtered_data.loc[filtered_data["Gender"] == selected_gender]

selected_name = st.sidebar.selectbox("Student", filtered_data["Name"])


# & C:\Users\asifm\AppData\Local\Programs\Python\Python313\python.exe -m streamlit run marksheet1.py