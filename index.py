import streamlit as st
import pandas as pd

#  Loading the CSV

st.title("Student Performance Dashboard - Stepwise")
df = pd.read_csv("students_data.csv")


# Show dataset

st.header("Dataset")
st.dataframe(df)

#  Sidebar - Filters 

st.sidebar.header("Filters")

# Course filter (exists because we checked required)
course = st.sidebar.selectbox("Select Course", options=["All"] + sorted(df["Course"].dropna().unique().tolist()))
if course != "All":
    filtered_df = df[df["Course"] == course].copy()
else:
    filtered_df = df.copy()

# City filter 
if "City" in df.columns:
    cities = sorted(df["City"].dropna().unique().tolist())
    selected_cities = st.sidebar.multiselect("Select City", options=cities, default=cities)
    if selected_cities:
        filtered_df = filtered_df[filtered_df["City"].isin(selected_cities)]

# Minimum marks slider (only if Marks exists)
if "Marks" in df.columns:
    min_val = int(df["Marks"].min())
    max_val = int(df["Marks"].max())
    default_min = min_val
    min_marks = st.sidebar.slider("Minimum Marks", min_val, max_val, default_min)
    filtered_df = filtered_df[filtered_df["Marks"] >= min_marks]

# Gender radio (only if Gender exists)
if "Gender" in df.columns:
    gender_choices = ["All"] + sorted(df["Gender"].dropna().unique().tolist())
    gender = st.sidebar.radio("Select Gender", gender_choices)
    if gender != "All":
        filtered_df = filtered_df[filtered_df["Gender"] == gender]

# Show filtered dataset
st.header("Filtered Data")
st.dataframe(filtered_df)

#summery matrix
st.header("Summary Statistics (Filtered Data)")
total_students = len(filtered_df)
avg_marks = filtered_df["Marks"].mean() if "Marks" in filtered_df.columns and total_students > 0 else None
avg_attendance = filtered_df["Attendance"].mean() if "Attendance" in filtered_df.columns and total_students > 0 else None

st.write(f"Total students: {total_students}")
if avg_marks is not None:
    st.write(f"Average Marks: {avg_marks:.2f}")
else:
    st.write("Average Marks: N/A")

if avg_attendance is not None:
    st.write(f"Average Attendance: {avg_attendance:.2f}")
else:
    st.write("Average Attendance: N/A (Attendance column missing)")
#search by name
st.header("Search Student by Name")
search_name = st.text_input("Enter full or partial name")
if search_name:
    results = df[df["Name"].str.contains(search_name, case=False, na=False)]
    st.write(results)
else:
    st.write("Type a name above to search.")

#button
st.header("Quick Actions")
if st.button("Show Top Performers (Marks > 90)"):
    if "Marks" in df.columns:
        top = df[df["Marks"] > 90].sort_values(by="Marks", ascending=False)
        st.write(top)
    else:
        st.warning("Marks column not found.")

if st.button("Show All Data"):
    st.dataframe(df)

#charts
st.header("Charts")
if "Name" in filtered_df.columns and "Marks" in filtered_df.columns and len(filtered_df) > 0:
    st.subheader("Marks by Student (bar chart)")
    st.bar_chart(filtered_df.set_index("Name")["Marks"])
else:
    st.info("Not enough data to show Marks bar chart.")

if "Name" in filtered_df.columns and "Attendance" in filtered_df.columns and len(filtered_df) > 0:
    st.subheader("Attendance by Student (line chart)")
    st.line_chart(filtered_df.set_index("Name")["Attendance"])
else:
    st.info("Attendance column missing or not enough rows for attendance chart.")

#performance massage
st.header("Performance Message")
if avg_marks is None:
    st.info("Average marks not available.")
else:
    if avg_marks > 85:
        st.success("Excellent performance!")
    elif avg_marks >= 70:
        st.info("Good performance.")
    else:
        st.warning("Needs improvement.")