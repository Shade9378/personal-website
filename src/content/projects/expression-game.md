---
title: "Facial Expression Practise Game"
description: "A computer vision-based desktop game for practising facial expression recognition and imitation."
tags:
  - "Computer Vision"
  - "Machine Learning"
order: 7
category: past
contributors:
  - Anh Vu
thumbnail:
  src: /images/expression-game/live_practise.png
  alt: Application preview
links:
  - label: GitHub
    href: https://github.com/Shade9378/expression-game
  - label: Technical Details
    href: "https://github.com/Shade9378/expression-game/blob/main/output/technical_details.md"
---

<figure class="portfolio-screenshots"><img src="../../images/expression-game/live_practise.png" alt="Live practise" loading="lazy" /><img src="../../images/expression-game/recognition.png" alt="Recognition" loading="lazy" /><img src="../../images/expression-game/immitation.png" alt="Imitation" loading="lazy" /><figcaption style="text-align: center; font-weight: 700;">Demo of the application.</figcaption></figure>

## Project overview

I built a desktop game for practising seven facial expressions through recognition and imitation. It uses a webcam to give feedback and saves each player's progress locally.

<figure class="portfolio-figure"><div class="figure-scroll" tabindex="0" role="region" aria-label="Expression game real-time application architecture"><a href="../../images/expression-game/sys.svg" target="_blank" rel="noreferrer" aria-label="Open full-size figure: Expression game real-time application architecture"><img src="../../images/expression-game/sys.svg" alt="Expression game real-time application architecture" loading="lazy" /></a></div><figcaption>Figure 1: System architecture of the facial expression practise game.</figcaption></figure>

## Data and Preprocessing

For this project, I used FER2013, a dataset for facial expression recognition with seven classes: angry, disgust, fear, happy, sad, surprise and neutral. After filtering duplicate images shared across splits and conflicting training labels, the CNN experiments used 27,933 training, 3,543 validation and 3,589 test images. The official test set was retained.

During training and testing, the CNNs received grayscale images resized to 112 x 112, repeated across three channels and normalized using ImageNet values. Random flips, small geometric changes, and brightness and contrast changes were applied only during training.

For the feature experiments, I used 512 image features extracted by ResNet18, 96 facial landmark coordinates, and MediaPipe scores for facial movements (blendshapes). All five input combinations used the same images with successfully extracted features: 24,599 for training, 3,122 for validation and 3,169 for testing. These inputs were scaled using values calculated from the training data.

## Model Architecture Comparison

I fine-tuned ResNet18, MobileNetV3-Small and EfficientNet-B0 from ImageNet-pretrained weights, updating all layers for up to eight epochs on an RTX 4060 Laptop GPU. Each architecture was trained with three random seeds (42, 43 and 44); the model saved with the highest validation macro-F1 was evaluated on the test set.

<figure class="portfolio-figure"><div class="figure-scroll" tabindex="0" role="region" aria-label="CNN test accuracy and macro-F1 across three architectures"><a href="../../images/expression-game/cnn-comparison.svg" target="_blank" rel="noreferrer" aria-label="Open full-size figure: CNN test accuracy and macro-F1 across three architectures"><img src="../../images/expression-game/cnn-comparison.svg" alt="CNN test accuracy and macro-F1 across three architectures" loading="lazy" /></a></div><figcaption>Figure 2: Average test accuracy and macro-F1 across CNN architectures. Bars show the average; error lines show +/- one sample standard deviation across three training runs with different random seeds.</figcaption></figure>

## Feature Ablation

I trained a separate multilayer perceptron (MLP) for each input combination: image features, landmarks, landmarks with blendshapes, image features with landmarks, and all three together. ResNet18 stayed fixed while extracting image features. Each MLP used seed 42, with the saved model selected by validation macro-F1 and evaluated on the same test images.

<figure class="portfolio-figure"><div class="figure-scroll" tabindex="0" role="region" aria-label="FP32 feature representation comparison"><a href="../../images/expression-game/feature-comparison.svg" target="_blank" rel="noreferrer" aria-label="Open full-size figure: FP32 feature representation comparison"><img src="../../images/expression-game/feature-comparison.svg" alt="FP32 feature representation comparison" loading="lazy" /></a></div><figcaption>Test accuracy and macro-F1 for different model inputs</figcaption></figure>

## Deployment

I converted the seed-42 CNNs to ONNX and compared 32-bit floating point (FP32), 16-bit floating point (FP16) and 8-bit integers (INT8) on the test set. INT8 conversion used 256 training images to set the numerical ranges.

<figure class="portfolio-figure"><div class="figure-scroll" tabindex="0" role="region" aria-label="CNN classification performance by ONNX precision"><a href="../../images/expression-game/quantization-comparison.svg" target="_blank" rel="noreferrer" aria-label="Open full-size figure: CNN classification performance by ONNX precision"><img src="../../images/expression-game/quantization-comparison.svg" alt="CNN classification performance by ONNX precision" loading="lazy" /></a></div><figcaption>Test accuracy and macro-F1 for FP32, FP16 and INT8 ONNX models</figcaption></figure>

<figure class="portfolio-figure"><div class="figure-scroll" tabindex="0" role="region" aria-label="CPU inference latency comparison"><a href="../../images/expression-game/cpu-latency.svg" target="_blank" rel="noreferrer" aria-label="Open full-size figure: CPU inference latency comparison"><img src="../../images/expression-game/cpu-latency.svg" alt="CPU inference latency for FP32, FP16 and INT8 models with standard deviation error bars" loading="lazy" /></a></div><figcaption>Average CPU inference latency per prediction (ms), measured over 200 predictions.</figcaption></figure>

The app uses ResNet18 FP32 through ONNX Runtime on the CPU. The model-selection code compares validation macro-F1 and inference speed, choosing the fastest model whose score is no more than 0.03 below the highest score.

I separated camera capture and model prediction into different threads. Each queue keeps only the newest frame or result, so older work does not build up. The app combines the latest prediction with earlier predictions so the displayed expression does not rapidly switch between labels when consecutive frames produce different results.

## Individual Calibration

The player first holds a neutral expression for at least two seconds while the app collects at least 40 samples of their facial measurements. The app then uses the median and variation of these measurements to establish a personal baseline for movement hints.

## Limitations

- Webcam predictions are frequently incorrect, particularly for neutral and disgust expressions.
- Some grayscale FER2013 reference images show expressions unclearly.

<p><a href="https://github.com/Shade9378/expression-game/blob/main/output/training_results.md" style="color: var(--accent);">Full experiments and results</a> | <a href="https://github.com/Shade9378/expression-game/blob/main/output/technical_details.md" style="color: var(--accent);">Implementation and calibration</a></p>

<style>
.portfolio-figure { margin: 1.8rem 0; }
.portfolio-figure .figure-scroll { overflow-x: auto; }
.portfolio-figure img { display: block; width: 100%; min-width: 600px; height: auto; }
.portfolio-figure figcaption { margin-top: .7rem; font-size: .9rem; line-height: 1.5; text-align: center; font-weight: 700; color: #383838; }
.portfolio-screenshots { margin-top: 2rem; }
.portfolio-screenshots img { display: block; max-width: 100%; height: auto; margin: 1.5rem auto; }
</style>
