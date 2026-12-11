---
title: "Wear OS App for Stress Detection"
description: "Native Wear OS app for stress detection using physiological and motion signals with local machine learning inference."
tags:
  - "Wear OS"
  - "Machine Learning"
  - "Physiological Sensing"
order: 6
category: past
contributors:
  - Anh Vu
thumbnail:
  src: /images/physio-stress-det/demo.gif
  alt: Application preview
links:
  - label: GitHub
    href: https://github.com/Shade9378/physio-stress-det
  - label: Technical Details
    href: "https://github.com/Shade9378/physio-stress-det/blob/main/outputs/technical_details.md"
---

<figure class="portfolio-screenshots"><img src="../../images/physio-stress-det/demo.gif" alt="Stress detection application demo" style="width: 320px;" loading="lazy" /><figcaption style="text-align: center; font-weight: 700;">Video 1: Demo of the application.</figcaption></figure>

## Project overview

I built a Wear OS app that uses movement and physiological signals to predict stress. It runs the model on the watch and saves predictions locally.

<figure class="portfolio-figure"><div class="figure-scroll" tabindex="0" role="region" aria-label="Wear OS live monitoring architecture"><a href="../../images/physio-stress-det/sys.svg" target="_blank" rel="noreferrer" aria-label="Open full-size figure: Wear OS live monitoring architecture"><img src="../../images/physio-stress-det/sys.svg" alt="Wear OS live monitoring architecture" loading="lazy" /></a></div><figcaption>Figure 2: System architecture of the Wear OS stress detection application.</figcaption></figure>

## Data and Preprocessing

For this project, I used [WESAD (Wearable Stress and Affect Detection)](https://archive.ics.uci.edu/dataset/465/wesad), a dataset for studying how wearable sensors can detect stress and emotional states. It contains physiological and movement recordings from 15 participants wearing wrist and chest sensors during a laboratory study, including baseline, stress and amusement conditions.

For this project, I used four wrist signals: three-axis acceleration (ACC), blood volume pulse (BVP/PPG), skin conductance (EDA), and skin temperature (TEMP). Only baseline and stress recordings were included; amusement and other conditions were excluded. The recordings were divided into 60-second windows with a 10-second step. Removing windows spanning multiple conditions left 1,671 baseline and 904 stress windows.

I evaluated each model using leave-one-subject-out (LOSO) evaluation: training on 14 participants and testing on the remaining participant, repeating this until all 15 participants had been used for testing.

During both training and testing, logistic regression, random forest, XGBoost and MLP received 48 features calculated from each 60-second window. CNN, TCN and sensor-specific encoders received the signal sequences from six channels: three acceleration axes, blood volume pulse, skin conductance and skin temperature.





## Model Architecture Comparison

<figure class="portfolio-figure"><div class="figure-scroll" tabindex="0" role="region" aria-label="Macro-F1 across seven experimental architectures"><a href="../../images/physio-stress-det/model-comparison.svg" target="_blank" rel="noreferrer" aria-label="Open full-size figure: Macro-F1 across seven experimental architectures"><img src="../../images/physio-stress-det/model-comparison.svg" alt="Macro-F1 across seven experimental architectures" loading="lazy" /></a></div><figcaption>Figure 3: Average test macro-F1 for each model architecture. Bars show the average; error lines show +/- one standard deviation across evaluation runs.</figcaption></figure>



## Feature Ablation

The sensors available on each watch can differ, so I trained a separate MLP for each sensor signal combination to predict stress using whichever sensors are available. All models use ACC; PPG, EDA, and TEMP are optional.

<figure class="portfolio-figure"><div class="figure-scroll" tabindex="0" role="region" aria-label="Macro-F1 across eight native live sensor combinations"><a href="../../images/physio-stress-det/sensor-comparison.svg" target="_blank" rel="noreferrer" aria-label="Open full-size figure: Macro-F1 across eight native live sensor combinations"><img src="../../images/physio-stress-det/sensor-comparison.svg" alt="Macro-F1 across eight native live sensor combinations" loading="lazy" /></a></div><figcaption>Figure 4: Macro-F1 comparison across available sensor combinations. Bars show the average; error lines show +/- one standard deviation across evaluation runs.</figcaption></figure>

In the app, if an optional signal cannot be accessed, the app uses the model trained for the remaining available signals.

## Deployment

I tested whether reducing numerical precision changed the accelerometer-only MLP's predictions. Macro-F1 was 0.789 with 32-bit floating point (FP32) and mixed 16-bit precision (FP16), and 0.788 with 8-bit integers (INT8). INT8 changed the predicted class for 17 windows.

The app filters the sensor readings and fills short gaps before calculating model inputs. The MLP has one hidden layer with 16 neurons and 129-433 learned parameters, depending on the sensors used. The exported model includes the values needed to normalize new readings in the same way as the training data.

Before loading a model, the app checks that its file matches the saved checksum and that it accepts the expected number of inputs and returns the expected output. Predictions run separately from the interface, with ONNX Runtime's thread counts set to one.

<figure class="portfolio-figure"><div class="figure-scroll" tabindex="0" role="region" aria-label="Wear OS emulator mean application latency by component"><a href="../../images/physio-stress-det/latency-breakdown.svg" target="_blank" rel="noreferrer" aria-label="Open full-size figure: Wear OS emulator mean application latency by component"><img src="../../images/physio-stress-det/latency-breakdown.svg" alt="Wear OS emulator mean application latency by component" loading="lazy" /></a></div><figcaption>Figure 5: Average application latency by processing stage on a Wear OS emulator.</figcaption></figure>

I measured each step from the last sensor reading to the screen update on a Wear OS x86_64 emulator. Logistic regression (LR) and the MLP each ran three accelerometer replay sessions, producing 48 predictions per model. The timings exclude model loading and the first 60 seconds of data collection.

## Limitations

- Evaluated on WESAD; real-world watch accuracy is unvalidated.
- Available sensors vary by watch.
- Performance measurements use an emulator or computer, not a physical watch.

<p><a href="https://github.com/Shade9378/physio-stress-det/blob/main/outputs/training_results.md" style="color: var(--accent);">Full experiments and results</a> | <a href="https://github.com/Shade9378/physio-stress-det/blob/main/outputs/technical_details.md" style="color: var(--accent);">Implementation and deployment</a></p>

<style>
.portfolio-figure { margin: 1.8rem 0; }
.portfolio-figure .figure-scroll { overflow-x: auto; }
.portfolio-figure img { display: block; width: 100%; min-width: 600px; height: auto; }
.portfolio-figure figcaption { margin-top: .7rem; font-size: .9rem; line-height: 1.5; text-align: center; font-weight: 700; color: #383838; }
.portfolio-screenshots { margin-top: 2rem; }
.portfolio-screenshots img { display: block; max-width: 100%; height: auto; margin: 1.5rem auto; }
</style>
