import streamlit as st
import pandas as pd
import altair as alt

#Page Title
st.title("Salary vs RBI Scatterplot")

#Get data
salaries = pd.read_csv("../Salaries.csv")   #for salary
batting = pd.read_csv("../Batting.csv")     #for RBIs and Team
fielding = pd.read_csv("../Fielding.csv")   #for position
master = pd.read_csv("../Master.csv")       #for name

#Merge data on playerID and yearID
merged = pd.merge(salaries, batting, on=["playerID", "yearID"], how="inner")

#Merge data with a formatted salary
merged["Salary"] = merged["salary"].apply(lambda x: f"${x:,.0f}")

#Merge data with positions
merged = pd.merge(merged, fielding, on=["playerID", "yearID"], how="left")

#Merge data with name
master["Name"] = master["nameFirst"] + " " + master["nameLast"]
merged = pd.merge(merged, master[["playerID", "Name"]], on="playerID", how="left")

#Drop rows with:
merged = merged.dropna(subset=["salary"])   #missing salary
merged = merged.dropna(subset=["RBI"])      #missing RBI

#Slider instructions
st.write("Use the slider to select the range of years:")

#Year slider
min_year = int(merged["yearID"].min())
max_year = int(merged["yearID"].max())
year_range = st.slider("Year Range", min_year, max_year, (min_year, max_year))

#Filter by year range
merged = merged[(merged["yearID"] >= year_range[0]) & (merged["yearID"] <= year_range[1])]

#Checkboxes for positions
positions = sorted(merged["POS"].dropna().unique())

#Checkbox instructions
st.write("Use the checkboxes to select the position(s):")

#Create 3 columns
col1, col2, col3 = st.columns(3)

#Layout checkboxes
selected_positions = []

with col1:
    for pos in positions[:4]:
        if st.checkbox(pos, value=True, key=f"col1_{pos}"):
            selected_positions.append(pos)

with col2:
    for pos in positions[4:8]:
        if st.checkbox(pos, value=True, key=f"col2_{pos}"):
            selected_positions.append(pos)

with col3:
    for pos in positions[8:]:
        if st.checkbox(pos, value=True, key=f"col3_{pos}"):
            selected_positions.append(pos)


#Position filter
filtered_data = merged[merged["POS"].isin(selected_positions)]

#Chart info
st.write("Here is the scatterplot for Salary and RBI:")

#Create chart
chart = alt.Chart(filtered_data).mark_circle(size=30, color='red').encode(
    x=alt.X("salary", title="Salary"),
    y=alt.Y("RBI", title="Runs Batted In"),
    tooltip=["Name", "playerID", "yearID", "Salary", "RBI", "POS"]
).interactive()

#Display Chart
st.altair_chart(chart, use_container_width=True)