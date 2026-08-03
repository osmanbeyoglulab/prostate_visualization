import streamlit as st
import os
import re
import base64
from pathlib import Path

st.markdown(
    "<h2 style='text-align: center; color: black;'>TF pair bimoran comparison between two conditions</h2>",
    unsafe_allow_html=True
)
st.write("")

datasets = ['GSE278936', 'EGAD00001008644']
comparisions1 = ['TRNA_vs_BPH', 'NEADT_vs_TRNA', 'CRPC_vs_NEADT']
comparisions2 = ['Benign_vs_Cancer']


@st.cache_data
def get_unique_prefixes_dict(directory: str, comparisions: list):
    """
    For each comparison string (e.g. 'TRNA_vs_BPH'), scan the directory
    for files named like '<TFpair>_<comparison>.png' and collect the
    unique TF pair prefixes.
    """
    dict_pairs = {}
    for comp in comparisions:
        pattern = rf"^(.+?)_{re.escape(comp)}\.png$"
        prefixes = set()
        for fname in os.listdir(directory):
            match = re.match(pattern, fname)
            if match:
                prefixes.add(match.group(1))
        dict_pairs[comp] = sorted(prefixes)
    return dict_pairs


@st.cache_data
def get_unique_prefixes(directory: str, comparisions: list):
    """
    For each comparison string (e.g. 'TRNA_vs_BPH'), scan the directory
    for files named like '<TFpair>_<comparison>.png' and collect the
    unique TF pair prefixes.
    """
    dict_pairs = {}
    
    pattern =  r"^(.+?_.+?)_.+\.png$"
    prefixes = set()
    for fname in os.listdir(directory):
        match = re.match(pattern, fname)
        if match:
            prefixes.add(match.group(1))

    return prefixes

tabs_font_css = """
<style>
div[class*="stSelectbox"] label { color: purple; }
</style>
"""
st.write(tabs_font_css, unsafe_allow_html=True)

# --- Dataset selection ---
dataset_option = st.selectbox(label='Dataset', options=datasets)

if dataset_option == 'GSE278936':
    comparisions = comparisions1
    dict_pairs_dict = get_unique_prefixes_dict(f"./data/bimoran/{dataset_option}", comparisions)
else:
    comparisions = comparisions2
    dict_pairs = get_unique_prefixes(f"./data/bimoran/{dataset_option}", comparisions)

# --- Compute prefixes for the selected dataset (cached per dataset+comparisons) ---


# --- Comparison + TF pair selection ---
c1, _, c2 = st.columns([1, 0.2, 1])
comparision_option = c1.selectbox(label='Comparison', options=comparisions)
if dataset_option == 'GSE278936':
    tfpair_option = c2.selectbox(label='TF pair', options=dict_pairs_dict[comparision_option])
else:
    tfpair_option = c2.selectbox(label='TF pair', options=dict_pairs)

# --- Show image ---
tfpair_img = f"./data/bimoran/{dataset_option}/{tfpair_option}_{comparision_option}.png"
if os.path.exists(tfpair_img):
    st.image(tfpair_img)
else:
    st.warning(f"Missing: {os.path.basename(tfpair_img)}")