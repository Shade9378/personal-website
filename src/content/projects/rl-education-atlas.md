---
title: "A Web-Based Interactive Literature Atlas for Reinforcement Learning in Education"
description: ""
category: past
order: 5.5
thumbnail:
  src: /images/rl-education-atlas/themes.png
  alt: Literature atlas showing connections between research themes
links:
  - label: GitHub
    href: "https://github.com/Shade9378/rl4ed_research_atlas"
  - label: Website
    href: "https://shade9378.github.io/rl4ed_research_atlas/"
tags:
  - Web Development
  - Reinforcement Learning
  - Education
---

## Project Overview

A web-based, space-themed interactive research atlas containing 88 research papers on reinforcement learning for education (RL4ED) from 1960 to 2026. Browse papers by year through a planetary timeline, explore different research themes in a 3D galaxy, or just search and read papers like you would in a normal database.

<div class="project-gallery">
  <figure>
    <a href="../../images/rl-education-atlas/timeline.png" target="_blank" rel="noreferrer">
      <img src="../../images/rl-education-atlas/timeline.png" alt="Timeline view showing papers grouped by publication year" loading="lazy" />
    </a>
  </figure>
  <figure>
    <a href="../../images/rl-education-atlas/themes.png" target="_blank" rel="noreferrer">
      <img src="../../images/rl-education-atlas/themes.png" alt="Themes view showing connections between papers and details of a selected paper" />
    </a>
  </figure>
</div>

## Tech Stack

| Component | Technology |
|---|---|
| Frontend | React, TypeScript, Vite |
| 3D rendering | Three.js, React Three Fiber, Drei |
| Visual effects | Custom GLSL shaders, React Three Postprocessing |
| Graph and timeline layout | D3.js, D3-force |
| State management | Zustand |
| Database | SQLite |
| Keyword search | SQLite FTS5, BM25 |
| Semantic search | Sentence Transformers, all-MiniLM-L6-v2 |
| Hybrid ranking | Reciprocal Rank Fusion (RRF) |
| Mathematical rendering | KaTeX |
| Browser runtime | Pyodide, ONNX Runtime Web |
| Browser persistence | IndexedDB |
| Offline support | Service Workers |
| Optional backend | Python, FastAPI, Uvicorn |
