import streamlit as st
from style import page_style, footer
import pandas as pd
from style import define_layout
import os
st.cache_data.clear()
st.cache_resource.clear()


# --- PAGE SETUP ----

st.set_page_config(
        page_title='Data Visulization',
        initial_sidebar_state="expanded",
        # layout="wide" 
)



define_layout(max_width='80%', padding_top='2rem', padding_right='0rem', padding_left='0rem', padding_bottom='0rem')


# ---- start main ---

emoji = "🔹" #"🔸" #"💠" #"🔹" # # #
tfpair_bimoran = st.Page(
    page = "tfpair_bimoran.py",
    title = "TFpair bimoran",
    icon = emoji,   #":material/chevron_right:"  ,
    default= True,
)


# -- NAVIGATION --



pg = st.navigation(
    {
       "": [tfpair_bimoran],
    }
)

pg.run()
