🧬 **drawProteins**
Protein Domain Architecture Visualization Tool
<p align="center"> <img src="https://img.shields.io/badge/Python-3.8+-blue?logo=python" /> <img src="https://img.shields.io/badge/Matplotlib-Visualization-orange?logo=matplotlib" /> <img src="https://img.shields.io/badge/Pandas-Data%20Processing-green?logo=pandas" /> <img src="https://img.shields.io/badge/Version-25.06.05-purple" /> </p> <p align="center"> <b>drawProteins</b> is a lightweight Python tool to visualize protein domain architectures from TSV/Excel files. It automatically detects protein lengths, draws domain blocks, assigns colors, generates legends, and exports high-quality PNG images and metadata TSV files. Ideal for bioinformatics pipelines, publications, and large-scale domain visualization (1000–5000+ entries). </p>

## 📌 Table of Contents

- [✨ Overview](#-overview)
- [🔍 Features](#-features)
- [📥 Installation](#-installation)
- [📄 Input File Format](#-input-file-format)
- [🚀 Usage](#-usage)
- [📤 Output Files](#-output-files)
- [🖼 Example Output](#-example-output)
- [⚙ Advanced Options](#-advanced-options)
- [💡 Recommended Project Structure](#-recommended-project-structure)
- [🤝 Contribution](#-contribution)
- [📄 License](#-license)

# ✨ Overview

drawProteins reads your annotated protein domain information
and produces clean, high-resolution domain architecture figures — automatically.

It intelligently:

✔ calculates optimal figure size based on protein count & length

✔ auto-assigns visually distinct colors (or uses colors from input)

✔ labels domains & generates a full legend

✔ exports publication-quality PNGs + TSV metadata for reproducibility

Perfect for: domain annotation datasets, proteome-wide visualization,
scientific figures, and automated workflows.

# 🔍 Features
| Feature                | Description                                    |
| ---------------------- | ---------------------------------------------- |
| 📂 Input Support       | `.xlsx`, `.tsv`, `.txt`                        |
| 🎨 Auto-coloring       | Random HSV colors with text contrast detection |
| 🎯 Domain Labels       | Toggle on/off (`--no-labels`)                  |
| 📐 Auto Layout         | Scales with 1–5000+ proteins                   |
| 🖼 High-Quality Export  | PNG (300 DPI)                                  |
| 🧾 Metadata Export     | TSV including domain → assigned HEX colors     |
| 🧮 Legend Generation   | Auto-built, sorted domain types                |
| 🔁 Reproducibility     | Same input → same visual architecture          |

# 📥 Installation

Clone the repository:
```
git clone https://github.com/duonguet/drawProteins.git

cd drawProteins
```
Install dependencies:
```
pip install pandas numpy matplotlib
```
