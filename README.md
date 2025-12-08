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
- [⚙ Language Settings](#-language-settings)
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

- **Clone the repository:**
```bash
git clone https://github.com/duonguet/drawProteins.git

cd drawProteins
```
- **Install dependencies:**
```bash
pip install pandas numpy==1.26.4 matplotlib==3.7.5 openpyxl
```


# 📄 Input File Format

- **Your data file must contain the following columns:**

| Column             | Description                                    |
| ------------------ | ---------------------------------------------- |
| `protein_id`       | Protein identifier                             |
| `domain_name`      | Domain name/type                               |
| `start`            | Domain start position (aa)                     |
| `end`              | Domain end position (aa)                       |
| `length`           | Full protein length                            |
| `color` (optional) | HEX color (`#RRGGBB`), otherwise auto-assigned |

- **Example:**
```powershell
protein_id    domain_name   start   end   length   color
P001          Kinase        10      85    320      #FF8800
P001          SH3           110     160   320
P002          AAA           50      200   600
```
- **Output (.PNG):**
<img width="3000" height="900" alt="test__1765165861" src="https://github.com/user-attachments/assets/646601ac-19ac-40c7-8738-16dc2379ee6c" />

# 🚀 Usage

- **Basic usage:**
```bash
python drawProteins.py -i input.xlsx
```

- **Specify output filename (without extension):**
```bash
python drawProteins.py -i input.tsv -o protein_architecture
```

- **Hide domain labels:**
```bash
python drawProteins.py -i data.xlsx --no-labels
```

- **Output files are timestamp-appended** to avoid overwriting:
```markdown
protein_architecture__1700000000.png
protein_architecture__1700000000.tsv
```


# 📤 Output Files
| File   | Description                                |
| ------ | ------------------------------------------ |
| `.png` | Final rendered figure                      |
| `.tsv` | Metadata of drawn domains incl. HEX colors |


# ⚙ Language Settings
JSON language settings — English/Vietnamese UI text
```json
{
  "LANG": "en",
  "choices": ["en", "vi"]
}
```


# 💡 Recommended Project Structure
```pgsql
drawProteins/
│
├── drawProteins.py
├── README.md
├── config.json           # language settings
├── example/
│     ├── test.xlsx
│     ├── output_test.png
│     └── output_test.tsv
└── named_colors.xlsx
```
Fully supports localization (EN/VI) if enabled in your config.


# 🤝 Contribution
Contributions are very welcome!

Opportunities for enhancement:
- Faster rendering for 10k+ proteins
- More export formats (SVG/PDF)
- Richer annotations & tooltips

Open an issue or submit a pull request anytime ✨


# 📄 License
MIT License — feel free to use & modify in your research.

# 
**👨‍🔬 Scientific and user-friendly — for protein domain visualization at any scale.**
