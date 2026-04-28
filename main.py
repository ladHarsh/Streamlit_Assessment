import streamlit as st
import pandas as pd
from datetime import datetime

if "step" not in st.session_state:
    st.session_state.step = 1
if "df" not in st.session_state:
    st.session_state.df = None
if "map" not in st.session_state:
    st.session_state.map = {}

st.title("csv tool")

def next():
    st.session_state.step += 1
def back():
    st.session_state.step -= 1

@st.cache_data
def load_file(f):
    return pd.read_csv(f)


if st.session_state.step == 1:
    f = st.file_uploader("upload file")
    if f:
        df = load_file(f)
        st.session_state.df = df
        st.dataframe(df.head(100))
        st.button("next", on_click=next)

elif st.session_state.step == 2:
    df = st.session_state.df
    cols = list(df.columns)
    user_id = st.selectbox("user id", cols)
    date = st.selectbox("date", cols)
    amount = st.selectbox("amount", cols)

    st.session_state.map = {
        "user_id": user_id,
        "date": date,
        "amount": amount
    }
    if st.button("back"):
        back()
    if st.button("next"):
        next()

elif st.session_state.step == 3:
    df = st.session_state.df
    m = st.session_state.map
    amt_col = m["amount"]
    date_col = m["date"]
    if not pd.to_numeric(df[amt_col], errors="coerce").notnull().all():
        st.error("amount not number")
    try:
        pd.to_datetime(df[date_col])
    except:
        st.error("date not correct")

    if st.checkbox("remove dup"):
        key = st.selectbox("key", df.columns)
        df = df.drop_duplicates(subset=[key])
    if st.checkbox("fill null"):
        val = st.text_input("value")
        df = df.fillna(val)
    if st.checkbox("add new col"):
        mul = st.number_input("mult", value=1)
        df["new_amount"] = df[amt_col] * mul
    st.session_state.df = df
    st.dataframe(df.head(100))

    if st.button("back"):
        back()
    if st.button("next"):
        next()
elif st.session_state.step == 4:
    df = st.session_state.df
    name = "file_" + str(datetime.now().strftime("%Y%m%d%H%M%S")) + ".csv"
    csv = df.to_csv(index=False)
    st.download_button("download", csv, file_name=name)

    if st.button("back"):
        back()
