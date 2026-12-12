import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import random

# 페이지 기본 설정
st.set_page_config(page_title="Generative Poster Studio", layout="centered")

st.title("Generative Poster Studio")
st.caption("Assignment #5: Interactive Generative Art Web App via GitHub & Streamlit")

# 사이드바 컨트롤
st.sidebar.header("Poster Controls")
stage = st.sidebar.selectbox(
    "Select Poster Stage",
    [
        "Stage 4: Cyber Topography (3D-like)",
        "Stage 3: Phyllotaxis Spiral (Interactive)",
        "Stage 2: Swiss Grid (Preset Style)",
        "Stage 1: Geometric Exploration (Simple)"
    ]
)

fig, ax = plt.subplots(figsize=(5, 6.6), dpi=200)
ax.set_xlim(0, 10)
ax.set_ylim(0, 13.3)
ax.axis('off')

# Stage 4: Cyber Topography (3D-like)
if "Stage 4" in stage:
    num_ridges = st.sidebar.slider("Number of Ridges", 15, 50, 32)
    peak_height = st.sidebar.slider("Mountain Elevation", 0.5, 3.0, 1.8)
    seed_shift = st.sidebar.slider("Terrain Phase Shift", 0.0, 6.28, 1.0)
    color_scheme = st.sidebar.selectbox("Color Gradient", ["Violet to Emerald", "Magenta to Gold", "Ice Blue"])

    bg_color = '#0D1117'
    fig.patch.set_facecolor(bg_color)
    ax.set_facecolor(bg_color)

    x = np.linspace(0.8, 9.2, 300)
    for i in range(num_ridges):
        depth = i / num_ridges
        y_base = 8.8 - depth * 6.5
        peak1 = peak_height * np.exp(-((x - (3.5 + 1.2 * np.sin(depth * 4 + seed_shift))) ** 2) / 1.4) * np.sin(depth * np.pi)
        peak2 = (peak_height * 0.7) * np.exp(-((x - (6.8 - 0.8 * np.cos(depth * 3 + seed_shift))) ** 2) / 1.1) * np.sin(depth * np.pi)
        ripple = 0.12 * np.sin(3.5 * x + depth * 8)
        y = y_base + peak1 + peak2 + ripple

        ax.fill_between(x, y - 1.5, y, color=bg_color, zorder=i*2)

        if color_scheme == "Violet to Emerald":
            color = (0.35*(1-depth) + 0.05*depth, 0.20*(1-depth) + 0.92*depth, 0.90*(1-depth) + 0.82*depth)
            accent = '#0DEBA8'
        elif color_scheme == "Magenta to Gold":
            color = (0.85*(1-depth) + 0.98*depth, 0.15*(1-depth) + 0.75*depth, 0.55*(1-depth) + 0.15*depth)
            accent = '#FFBE0B'
        else:
            color = (0.10*(1-depth) + 0.75*depth, 0.35*(1-depth) + 0.92*depth, 0.85*(1-depth) + 0.98*depth)
            accent = '#90E0EF'

        ax.plot(x, y, color=color, linewidth=1.1 + depth * 0.4, alpha=0.85, zorder=i*2 + 1)

    ax.text(0.8, 12.1, "CYBER", fontsize=22, fontweight='bold', color='#FFFFFF')
    ax.text(0.8, 11.4, "TOPOGRAPHY", fontsize=22, fontweight='light', color=accent)
    ax.plot([0.8, 9.2], [11.0, 11.0], color='#FFFFFF', alpha=0.25, linewidth=0.8)
    ax.text(0.8, 0.95, "GAUSSIAN ELEVATION MESH  |  HIDDEN-LINE 3D OCCLUSION", fontsize=6.5, color='#8B949E')
    ax.text(0.8, 0.6, "ASSIGNMENT #5  —  STREAMLIT INTERACTIVE EDITION", fontsize=6.5, color='#FFFFFF', alpha=0.75)

# Stage 3: Phyllotaxis Spiral
elif "Stage 3" in stage:
    nodes = st.sidebar.slider("Node Count", 15, 100, 45)
    spread = st.sidebar.slider("Radial Spread", 1.5, 4.5, 3.8)
    theme = st.sidebar.selectbox("Palette Theme", ["Neon", "Ocean", "Sunset"])

    themes = {
        "Neon": ["#3A86FF", "#8338EC", "#FF006E", "#FB5607", "#FFBE0B"],
        "Ocean": ["#03045E", "#0077B6", "#00B4D8", "#90E0EF", "#48CAE4"],
        "Sunset": ["#590D22", "#A4133C", "#FF4D6D", "#FF758F", "#FFB3C1"]
    }
    fig.patch.set_facecolor('#FFFFFF')
    theta = np.linspace(0, 8 * np.pi, nodes)
    r_vals = np.linspace(0.3, spread, nodes)

    for i, (t, rad) in enumerate(zip(theta, r_vals)):
        cx, cy = 5.0 + rad * np.cos(t), 5.8 + rad * np.sin(t)
        ax.add_patch(plt.Circle((cx, cy), 0.15 + (i/nodes)*0.45, color=themes[theme][i % 5], alpha=0.8))

    ax.text(0.8, 12.1, "INTERACTIVE: PHYLLOTAXIS", fontsize=14, fontweight='bold', color='#111111')
    ax.text(0.8, 11.5, f"Nodes: {nodes} | Spread: {spread} | Theme: {theme}", fontsize=9, color='#555555')

# Stage 2: Swiss Grid
elif "Stage 2" in stage:
    preset_choice = st.sidebar.radio("Preset Style", ["Swiss Grid", "Brutalist Noir"])
    presets = {
        "Swiss Grid": {"bg": "#ECEBE4", "colors": ["#D62828", "#003049", "#111111"], "title": "SWISS GRID"},
        "Brutalist Noir": {"bg": "#1A1A1A", "colors": ["#FFFFFF", "#FF4D00", "#777777"], "title": "NOIR MATRIX"}
    }
    cfg = presets[preset_choice]
    fig.patch.set_facecolor(cfg["bg"])

    for row in range(4):
        for col in range(3):
            gx, gy = 1.0 + col * 2.8, 1.5 + row * 2.2
            c = cfg["colors"][(row + col) % len(cfg["colors"])]
            if (row + col) % 2 == 0:
                ax.add_patch(plt.Circle((gx + 1.1, gy + 0.9), 0.85, color=c, alpha=0.9))
            else:
                ax.add_patch(plt.Rectangle((gx + 0.2, gy + 0.1), 1.8, 1.6, color=c, alpha=0.9))

    ax.text(0.8, 12.1, cfg["title"], fontsize=18, fontweight='bold', color=cfg["colors"][-1])
    ax.plot([0.8, 9.2], [11.1, 11.1], color=cfg["colors"][-1], linewidth=1.8)

# Stage 1: Geometric Exploration
else:
    count = st.sidebar.slider("Square Count", 10, 60, 30)
    seed = st.sidebar.number_input("Random Seed", value=42, step=1)
    random.seed(seed)

    fig.patch.set_facecolor('#F7F5F0')
    palette = ['#1D3557', '#457B9D', '#E63946', '#F4A261', '#2A9D8F']
    for _ in range(count):
        x, y = random.uniform(1, 8.2), random.uniform(1.2, 9.8)
        s = random.uniform(0.4, 1.4)
        ax.add_patch(plt.Rectangle((x, y), s, s, angle=random.choice([0, 45]),
                                   color=random.choice(palette), alpha=0.75))

    ax.text(0.8, 12.0, "GEOMETRIC", fontsize=18, fontweight='bold', color='#1D3557')
    ax.text(0.8, 11.4, "EXPLORATION 01", fontsize=10, color='#457B9D')

plt.tight_layout(pad=0)
st.pyplot(fig)
