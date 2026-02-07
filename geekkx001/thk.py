import streamlit as st
import mysql.connector
import pandas as pd
def connect_db():
    try:
        db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="my new datas"  
        )
        return db
    except:
        st.error("Database connection failed")
        return None
def add_record(id,name, adm, course, email):
    if id=="" or name == "" or adm == "" or course == "" or email == "":
        st.warning("All fields are required")
        return
    db = connect_db()
    if db is None:
        return

    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO main_records (id,student_name, admission_number, course, email) VALUES (%s,%s, %s, %s, %s)",
        (id,name, adm, course, email)
    )
    db.commit()
    db.close()
    st.success("Record added successfully")
def get_records():
    db = connect_db()
    if db is None:
        return []
    cursor = db.cursor()
    cursor.execute("SELECT id, student_name, admission_number, course, email FROM main_records")
    records = cursor.fetchall()
    db.close()
    return records
def delete_record(adm):
    db = connect_db()
    if db is None:
        return
    cursor = db.cursor()
    cursor.execute("DELETE FROM main_records WHERE admission_number=%s", (adm,))
    db.commit()
    db.close()
    st.success(f"Record with Admission Number {adm} deleted")
st.title("Student Data System")
st.header("Add a New Student")
id = st.number_input("your id")
name = st.text_input("Student Name")
adm = st.number_input("Admission Number")
courses = ["Computer Science", "Engineering", "Physics", "Chemistry", "Biology"]
course = st.selectbox("Select Course", courses)

email = st.text_input("Email")
if st.button("Add"):
    add_record(id,name, adm, course, email)
st.header("View All Students")
if st.button("View Records"):
    records = get_records()
    if records:
        df = pd.DataFrame(records, columns=["id", "Student Name", "Admission Number", "Course", "Email"])
        st.dataframe(df)
    else:
        st.info("No records found")
st.subheader("Delete a Student")
adm_to_delete = st.text_input("Enter Admission Number to Delete")
if st.button("Delete"):
    if adm_to_delete == "":
        st.warning("Enter Admission Number to delete")
    else:
        delete_record(adm_to_delete)
