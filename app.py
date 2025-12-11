
import numpy as np
import matplotlib.pyplot as plt
import streamlit as st
from bbb_model import (
    size_transfer_function,
    corona_tiny,
    corona_mid,
    corona_large,
    endocytosis_efficiency_function,
    compute_probability_only_size
)

st.set_page_config(page_title="Size-Only BBB Model v2", layout="wide")

st.title("Nanoplastic Size-Dependent BBB Modeling")

size_nm = st.slider(
    "Nanoplastic Particle Size (nm)",
    1.0, 500.0, 80.0, 1.0
)

prob = compute_probability_only_size(size_nm)

st.subheader("Modeled Probability for ApoE3-mediated BBB Crossing")
st.metric("Estimated Probability", f"{prob*100:.1f}%")

sizes = np.linspace(1,500,400)

# === CORONA STABILITY (3 GRAPH SET) ===
st.header("Predicted ApoE3 Corona Stability Across Nanoplastic Sizes")

# Graph 1 – Tiny particles
tiny_scores = [corona_tiny(s) for s in sizes]
fig1, ax1 = plt.subplots()
ax1.plot(sizes, tiny_scores)
ax1.set_xlabel("Nanoplastic Size (nm)")
ax1.set_ylabel("Corona Likelihood (0–1)")
ax1.set_title("Corona Formation: Very Tiny Particles (<10 nm)")
ax1.axvline(size_nm, linestyle="--")
st.pyplot(fig1)

# Graph 2 – Mid-range strong binding
mid_scores = [corona_mid(s) for s in sizes]
fig2, ax2 = plt.subplots()
ax2.plot(sizes, mid_scores)
ax2.set_xlabel("Nanoplastic Size (nm)")
ax2.set_ylabel("Corona Likelihood (0–1)")
ax2.set_title("Corona Formation: Mid-Sized Strong ApoE3 Binding (50–150 nm)")
ax2.axvline(size_nm, linestyle="--")
st.pyplot(fig2)

# Graph 3 – Large unstable coronas
large_scores = [corona_large(s) for s in sizes]
fig3, ax3 = plt.subplots()
ax3.plot(sizes, large_scores)
ax3.set_xlabel("Nanoplastic Size (nm)")
ax3.set_ylabel("Corona Likelihood (0–1)")
ax3.set_title("Corona Formation: Large Particles (>200 nm) – Weak/Unstable")
ax3.axvline(size_nm, linestyle="--")
st.pyplot(fig3)

# === ENDOCYTOSIS MODEL ===
st.header("Size-Dependent Endocytic Uptake Model")

endo_scores = [endocytosis_efficiency_function(s) for s in sizes]
fig4, ax4 = plt.subplots()
ax4.plot(sizes, endo_scores)
ax4.set_xlabel("Nanoplastic Size (nm)")
ax4.set_ylabel("Endocytosis Efficiency (0–1)")
ax4.set_title("Size-Dependent Endocytic Uptake Model")
ax4.axvline(size_nm, linestyle="--")
st.pyplot(fig4)
