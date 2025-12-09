import streamlit as st
import matplotlib.pyplot as plt
import random

st.set_page_config(page_title="Bioinformatics Color Demo", layout="centered")
st.title("🧬 Bioinformatics Color Visualization Demo")
st.write("Created by **Terkuma Saaondo** for **G-iHub**")

def random_dna(length):
    return ''.join(random.choice("ATCG") for _ in range(length))

seq_len = st.slider("Select DNA sequence length", 20, 500, 120)
dna = random_dna(seq_len)
st.code(dna, language="text")

st.subheader("🎨 Choose Colors for Visualization")
bar_color = st.color_picker("Histogram Color", "#0083B8")
point_color = st.color_picker("Mutation Marker Color", "#FF4B4B")
brightness = st.slider("Adjust Brightness (0 = dark, 100 = bright)", 0, 100, 50)

def adjust_color(hex_color, factor):
    hex_color = hex_color.lstrip('#')
    rgb = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
    new_rgb = tuple(min(255, int(c + factor * 2.5)) for c in rgb)
    return '#%02x%02x%02x' % new_rgb

final_color = adjust_color(bar_color, brightness)

st.subheader("📊 DNA Sequence Length Bar (Dynamic Color)")
plt.figure(figsize=(5,1))
plt.bar([0], [seq_len], color=final_color)
plt.xticks([])
plt.ylabel("Length")
st.pyplot(plt)

st.subheader("🧬 Mutation Positions (Colored Widgets Demo)")
mut_positions = sorted(random.sample(range(seq_len), k=10))
plt.figure(figsize=(10,2))
plt.scatter(mut_positions, [1]*len(mut_positions), color=point_color, s=120)
plt.yticks([])
plt.xlabel("Sequence Position")
plt.title("Mutation Sites")
st.pyplot(plt)

st.success("App ready for Streamlit Cloud deployment! 🚀")
