---
title: "Design of Progress-Aware Hint Systems for CTF-Based Cybersecurity Education"
shortTitle: "Design of Progress-Aware Hint Systems for CTF-Based Cybersecurity Education"
description: "Investigate progress-aware learning support for CTF-based cybersecurity education"
category: current
order: 1
featured: true
status: "Research"
affiliation: "CMU REUSE"
contributors:
  - Anh Vu
  - Marko Morrison
  - Hanan Hibshi (supervisor)
tags:
  - LLM
  - Education
  - Cybersecurity
  - HCI
links:
  - label: GitHub
    href: "https://github.com/Shade9378/ctf_hint_gen"
  - label: Extended Abstract
    href: "https://drive.google.com/file/d/1pHGl7DiOMKcSf9NytFJ0lZor3Rg_zCMY/view"
abstract: >-
  Hints are often used to scaffold learners in Capture-the-Flag (CTF) challenges, but existing hints are typically static and can be ineffective because learners become stuck at different points in the process, motivating adaptive support based on demonstrated progress. Existing progress-aware feedback systems often rely on instructor-authored models and rules, requiring substantial authoring effort across challenges, and while large language models (LLMs) may reduce this burden, unconstrained use can produce inaccurate or inconsistent guidance and expose systems to manipulation. To investigate these design choices, we design progress-aware CTF hint systems in terms of two functions: constructing a milestone model of the challenge solution and tracking learner progress through that model to select appropriate hints. Using this design, we implemented three systems: rule-based, direct-LLM, and hybrid, with the latter combining evidence-based progress tracking with LLM-generated milestone models from execution-verified solution traces. Future work will compare these architectures on hint accuracy, relevance, consistency, learner outcomes, and expert authoring effort.
thumbnail:
  src: /images/ctf-hint-systems/example_flow.png
  alt: Example learner progress and hint allocation flow
gallery:
  - src: "/images/ctf-hint-systems/overview.png"
    alt: "Figure 1: Architectural abstraction for adaptive CTF hint systems"
  - src: "/images/ctf-hint-systems/comparison.png"
    alt: "Table 1: Comparison of hint-system architectures."
  - src: "/images/ctf-hint-systems/example_flow.png"
    alt: "Figure 2: Example evidence-matching process for picoCTF 2022 Operation Oni challenge."
  - src: "/images/ctf-hint-systems/milestones_model.png"
    alt: "Figure 3: LLM-based milestone model generation and verification loop."
---

## Demo

<img src="../../images/ctf-hint-systems/demo.png" alt="Demo interface" loading="lazy" style="display: block; width: 100%; height: auto;" />

## Limitations

**Limited visibility into student activities:** Right now, the system primarily relies on commands and outputs captured through the provided webshell to track student progress. This can be problematic when students work outside of the webshell, such as writing scripts in VS Code, using GUI-based tools like Wireshark, or manipulating the DOM through browser developer tools. Future work would include exploring ways to capture student activities across different tools and interfaces and determining how to incorporate these different sources of information into the existing progress-tracking mechanism without introducing too much noise or compromising student privacy.

**Incomplete milestone graph coverage:** Many times there are multiple ways to solve a CTF challenge, and the milestone graph may not account for all possible solution paths, so even if a student is making valid progress toward the solution, the system may fail to recognize it and generate hints that direct the student back toward a solution path represented in the graph. For this reason, instructors should try to take into consideration as many alternative solution paths as possible when constructing the graph. For the hybrid system, running the LLM solver multiple times could help discover additional solution paths and improve graph coverage, although this would also increase computational costs.

**Hint quality is not guaranteed:** While the solution verification loop helps ensure that the solution context used to generate hints is valid, this does not necessarily translate into good pedagogical hints. The LLM can still generate hints that are too vague, reveal too much of the solution, or are not appropriate given the student's current understanding.
