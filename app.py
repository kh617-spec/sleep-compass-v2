import streamlit as st

from common import (
    show_about,
    show_detail_diagnosis,
    show_home,
    show_simple_diagnosis,
)

page = st.session_state.pop("_main_page", "home")

if page == "simple":
    show_simple_diagnosis()
elif page == "detail":
    show_detail_diagnosis()
elif page == "about":
    show_about()
else:
    show_home()
