import streamlit as st
import pandas as pd
from datetime import datetime
import re

# creating SQL connection
#%%
import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="admin",
    database="cricbuzz_db",
    port=3306
)

cursor = conn.cursor()

print("Connected to MySQL successfully!")

