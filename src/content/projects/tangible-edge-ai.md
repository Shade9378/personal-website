---
title: "Supporting the Training and Deployment of Computer Vision Models for Card-Based Tangible User Interfaces"
shortTitle: "Supporting the Training and Deployment of Computer Vision Models for Card-Based Tangible User Interfaces"
description: ""
order: 2
featured: true
thumbnail:
  src: /images/tangible-edge-ai/real-world-card-detection.png
  alt: Real-world card detection with predicted bounding boxes and labels
contributors:
  - Anh Vu
  - Paul Bible (supervisor)
tags:
  - Computer Vision
  - Embedded AI
---

## Project Overview

Card-based tangible user interfaces (TUIs) use physical cards as a means of interacting with digital systems and can be used to create a wide range of educational activities and games. Many existing systems, however, rely on electronic tags or predefined visual markers to identify cards, making it difficult to support existing card sets or custom designs. Learning-based object detection offers a more flexible alternative, but developing and deploying these models often requires technical expertise and computational resources that educators and non-expert developers may not have access to.

In this project, we are developing a pipeline that brings together semi-synthetic training data generation, model training, and deployment to simplify the process of creating custom card detectors. Central to this pipeline is the ability to automatically generate diverse and representative training data from a limited number of real-world images, reducing the need for manual data collection and annotation. We investigate how to generate training data that allows models to generalize well to real-world conditions, how visual similarities between cards affect the models’ ability to distinguish them, and which data generation and model training configurations work well for different card sets and imaging conditions.

We are also developing a real-time object detection pipeline on the Khadas VIM3 to investigate how model optimization and the design of the surrounding inference pipeline can improve end-to-end throughput and reduce latency on resource-constrained edge devices.

Ultimately, we hope to provide a tool that allows educators, hobbyists, and other non-expert developers to create and deploy their own card-based interactive systems without requiring extensive technical expertise or expensive computing hardware.

## Preliminary Results

### Model Training (Custom Card)

The preliminary experiments used COCO-pretrained YOLOv8n with a learning rate of 1e-4, an image size of 640, and a batch size of 32. Training was evaluated at 10, 20, and 30 epochs across five random seeds (0-4), using an NVIDIA A100 GPU on Purdue Anvil.

<div class="project-gallery">
  <figure>
    <a href="../../images/tangible-edge-ai/detection-performance-by-epoch.png" target="_blank" rel="noreferrer">
      <img src="../../images/tangible-edge-ai/detection-performance-by-epoch.png" alt="Detection performance at 10, 20, and 30 training epochs, with mAP50 and mAP50-95 curves and error bars" loading="lazy" />
    </a>
    <figcaption>Image 1: Detection performance across training epochs</figcaption>
  </figure>
  <figure>
    <a href="../../images/tangible-edge-ai/card-detector-training-curves.png" target="_blank" rel="noreferrer">
      <img src="../../images/tangible-edge-ai/card-detector-training-curves.png" alt="Training and validation losses, precision, recall, and mAP for the card detector" loading="lazy" />
    </a>
    <figcaption>Image 2: Card detector training and validation curves</figcaption>
  </figure>
</div>

### Real-World Demonstration (Window device)

<div class="project-gallery">
  <figure>
    <a href="../../images/tangible-edge-ai/real-world-card-detection.png" target="_blank" rel="noreferrer">
      <img src="../../images/tangible-edge-ai/real-world-card-detection.png" alt="Camera image of physical command and number cards with predicted bounding boxes, class labels, and confidence scores" loading="lazy" />
    </a>
    <figcaption>Image 3: Real-world card detection on a Windows device</figcaption>
  </figure>
</div>

### Model Training (52-card deck, includes jokers)

An additional experiment used a 52-card deck with the same setup and training hyperparameters.

<div class="project-gallery">
  <figure>
    <a href="../../images/tangible-edge-ai/playing-card-training-curves.png" target="_blank" rel="noreferrer">
      <img src="../../images/tangible-edge-ai/playing-card-training-curves.png" alt="Training and validation curves for the playing-card detector" loading="lazy" />
    </a>
    <figcaption>Image 4: Playing-card detector training and validation curves</figcaption>
  </figure>
  <figure>
    <a href="../../images/tangible-edge-ai/playing-card-class-results.png" target="_blank" rel="noreferrer">
      <img src="../../images/tangible-edge-ai/playing-card-class-results.png" alt="Per-class evaluation results for playing cards and jokers, with an aggregate row reporting 4,983 images and 25,150 instances" loading="lazy" style="max-width: 640px; display: block; margin-inline: auto;" />
    </a>
    <figcaption>Image 5: Per-class playing-card detection results</figcaption>
  </figure>
</div>

### Edge Inference on Khadas VIM3

The inference pipeline was benchmarked over 1,000 frames at five input resolutions, with a maximum frame rate of 30 FPS. The comparison includes the Khadas demo baseline, optimized synchronous and asynchronous pipelines with and without display, and a no-processing reference. Each table entry reports FPS +/- standard deviation and average frame latency in milliseconds.

<div class="project-gallery">
  <figure>
    <a href="../../images/tangible-edge-ai/vim3-inference-benchmarks.png" target="_blank" rel="noreferrer">
      <img src="../../images/tangible-edge-ai/vim3-inference-benchmarks.png" alt="Khadas VIM3 benchmark table comparing FPS, standard deviation, and average frame latency across six pipeline configurations and five input resolutions" loading="lazy" />
    </a>
    <figcaption>Table 1: Preliminary inference performance on Khadas VIM3 over 1,000 frames</figcaption>
  </figure>
</div>
