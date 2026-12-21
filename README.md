# CBA 2026 – Embedded NMPC Based on a Physics-Informed Recurrent Neural Network

This repository contains all materials associated with the paper _“NMPC Embarcado Baseado em Rede Neural Artificial Recorrente Fenomenologicamente Informada Aplicado a Tanques Esféricos”_ (Embedded NMPC Based on a Physics-Informed Recurrent Neural Network Applied to Spherical Tanks), by Silas H. A. Araújo, Raony M. Fontes, and Márcio A. F. Martins, published at the **XXVI Congresso Brasileiro de Automática (CBA 2026)**.

The paper presents a Nonlinear Model Predictive Controller (NMPC) embedded on a Raspberry Pi to control the liquid level in a system of two cascaded spherical tanks. A Physics-Informed Recurrent Neural Network (PIRNN) acts both as the internal model of the NMPC and as a virtual analyzer, maintaining control even when measurements are unavailable.

This repository includes the full system implementation: the PIRNN training pipeline, the NMPC, and the TankSim simulation environment used in the Hardware-in-the-Loop (HIL) setup described in the article.

The work was presented at CBA 2026, held in São Paulo, Brazil, from October 6 to 9, 2026. Please note that some parts of the code, such as comments and image generation functions, are written in Portuguese, as the visual outputs and documentation were tailored for a Portuguese-speaking audience.

## Previous Work

This study extends the paper _“Embarque de Rede Neural Recorrente Fenomenologicamente Informada para Controle de Nível em Tanques Esféricos”_, presented at SBAI 2025, in which the PIRNN was embedded on an Arduino UNO as a virtual analyzer for a PI controller. Its materials are available at [silash35/SBAI-2025-2287](https://github.com/silash35/SBAI-2025-2287).

## Citation

This repository provides a **CITATION.cff** file, which enables GitHub to automatically generate citation information for this work. The corresponding BibTeX entry can be obtained directly through the GitHub interface by clicking the **“Cite this repository”** button on the repository page.

The citation metadata follows the **Citation File Format (CFF)** specification. More information about CFF is available at: https://citation-file-format.github.io/

## 📁 Folder Structure

This project organizes its components into distinct folders. Where necessary, markdown files provide more detailed guidance.

### 📂 `LaTeX/`

> ⚠️ **Note:** All materials in this folder are written in **Portuguese**, as the event took place in Brazil.

This folder contains the LaTeX source files for the presentation slides and the technical article.

### 📂 `PyTorch/`

This folder contains the code used to create and train the PIRNN using the PyTorch library.

### 📂 `TankSim/`

This folder contains the code for the TankSim software, developed in Python using the Qt framework, along with the controller API and command-line tools for benchmarks and image generation. TankSim simulates the tank system, enables setpoint adjustments, and communicates with the controller running on the Raspberry Pi.
