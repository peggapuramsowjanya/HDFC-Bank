import streamlit as st
import pandas as pd
from supabase import create_client

SUPABASE_URL =  "https://srjqalosswwmkbuwpmfw.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InNyanFhbG9zc3d3bWtidXdwbWZ3Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjYwNDIyNjYsImV4cCI6MjA4MTYxODI2Nn0.2YXR9Pw6LNUSzQHRYCbCgDl56mdx6l2vXIkCKxiq6uk"

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

st.title("HDFC BANK (supabase)")
menu = ["REGISTER","VIEW"]
choice = st.sidebar.selectbox("Menu",menu)

if choice == "REGISTER":
    name=st.text_input("Enter name")
    age=st.number_input("AGE",min_value=18)
    account=int(st.number_input("ACCOUNT NUMBER"))
    bal=st.number_input("BALANCE",min_value=500)
    if st.button("Save"):
        supabase.table("users").insert({
            "name": name,
            "age": age,
            "account": account,
            "balance":bal}).execute()
        st.success("user added successfully")

if choice == "VIEW":
    st.subheader("view users")
    data = supabase.table("users").select("*").execute()
    df = pd.DataFrame(data.data)
    st.dataframe(df)
    
