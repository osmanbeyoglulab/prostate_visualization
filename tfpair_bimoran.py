import streamlit as st
import os
import re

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
    For each comparison string, scan the directory for files named
    like '<TFpair>_<comparison>.png' and collect unique TF pair prefixes.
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


tabs_font_css = """
<style>
div[class*="stSelectbox"] label { color: purple; }
</style>
"""
st.write(tabs_font_css, unsafe_allow_html=True)

# --- Dataset selection ---
c1, _, c2 = st.columns([1, 0.2, 1])
dataset_option = c1.selectbox(label='Dataset', options=datasets)

if dataset_option == 'GSE278936':
    comparisions = comparisions1
else:
    comparisions = comparisions2

# Both datasets: scan the same subfolder structure
spatial_dir = f"./data/bimoran/{dataset_option}/spatial_plot"
dict_pairs_dict = get_unique_prefixes_dict(spatial_dir, comparisions)

comparision_option = c2.selectbox(label='Comparison', options=comparisions)

# --- Scatter plot ---
scatter_img = f"./data/bimoran/{dataset_option}/scatter_plot/shift_scatter_{comparision_option}.png"
st.write(scatter_img)
if os.path.exists(scatter_img):
    st.image(scatter_img)
else:
    st.warning(f"Missing: {os.path.basename(scatter_img)}")

# --- TF pair selection ---
tfpair_option = st.selectbox(label='TF pair', options=dict_pairs_dict[comparision_option])

# --- Spatial plot ---
tfpair_img = f"./data/bimoran/{dataset_option}/spatial_plot/{tfpair_option}_{comparision_option}.png"
if os.path.exists(tfpair_img):
    st.image(tfpair_img)
else:
    st.warning(f"Missing: {os.path.basename(tfpair_img)}")