#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
drawProteins – Protein Domain Architecture Visualization Tool
-------------------------------------------------------------

A clean, production-ready Python script for drawing protein domain architectures
from Excel/TSV datasets. Supports auto-coloring, customizable domain colors,
legend generation, and exporting high-resolution PNG images + metadata TSV.

Author: Duong Nguyen Hong
Email: duongnguyen96uet@gmail.com
Refactor: 2025-11
"""

import argparse
import logging
import os
import time
import re
import json

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches


__version__ = "25.06.05"

# ============================================================
#                      Localization Strings
# ============================================================

CONFIG_PATH = "config.json"
LANG = "en"
AVAILABLE_LANG = ["vi", "en"]

TEXT = {
    "vi": {
        "arg_input": "Đường dẫn tới file data (.xlsx/.tsv)",
        "arg_output": "Tên file output (không cần đuôi)",
        "arg_no_labels": "Tắt tên domain",
        "reading_file": "Đang đọc dữ liệu từ file:",
        "unsupported_format": "Không hỗ trợ định dạng file:",
        "invalid_color": "Mã màu không hợp lệ cho domain",
        "random_color": "Sẽ dùng màu ngẫu nhiên.",
        "total_proteins": "Số lượng protein:",
        "max_length": "Chiều dài lớn nhất:",
        "fig_size": "Kích thước hình:",
        "done": "Đã vẽ xong!",
        "image_saved": "Ảnh xuất:",
        "tsv_saved": "Metadata TSV:",
        "plot_title": "Cấu trúc Domain Protein",
        "legend_title": "Các loại Domain",
        "xlabel": "Vị trí axit amin (aa)"
    },

    "en": {
        "arg_input": "Path to input data file (.xlsx/.tsv)",
        "arg_output": "Output filename (without extension)",
        "arg_no_labels": "Hide domain labels",
        "reading_file": "Reading input file:",
        "unsupported_format": "Unsupported file format:",
        "invalid_color": "Invalid hex color for domain",
        "random_color": "A random color will be used.",
        "total_proteins": "Total proteins:",
        "max_length": "Max protein length:",
        "fig_size": "Figure size:",
        "done": "Rendering completed!",
        "image_saved": "Image saved:",
        "tsv_saved": "Metadata TSV saved:",
        "plot_title": "Protein Domain Architecture",
        "legend_title": "Domain Types",
        "xlabel": "Amino Acid Position (aa)"
    }
}


# ============================================================
#                      Logging Setup
# ============================================================

logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s] [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S"
)
logger = logging.getLogger(__name__)


# ============================================================
#                      Utility Functions
# ============================================================

def load_language_config():
    global LANG, AVAILABLE_LANG

    if not os.path.exists(CONFIG_PATH):
        return

    try:
        with open(CONFIG_PATH, "r", encoding="utf-8") as f:
            config = json.load(f)

        # LANG
        if "LANG" in config and config["LANG"] in AVAILABLE_LANG:
            LANG = config["LANG"]

    except Exception as e:
        logging.error(f"{CONFIG_PATH}: {e}")


def read_input_file(filepath: str) -> pd.DataFrame:
    """Read protein data from Excel or TSV.

    Args:
        filepath (str): Path to input .xlsx/.tsv file.

    Returns:
        pd.DataFrame: Loaded dataset.

    Raises:
        ValueError: If file extension is unsupported.
    """
    ext = os.path.splitext(filepath)[-1].lower()
    logger.info(f"{TEXT[LANG]['reading_file']} {filepath}")

    if ext == ".xlsx":
        return pd.read_excel(filepath)

    if ext in [".tsv", ".txt"]:
        return pd.read_csv(filepath, sep="\t")

    raise ValueError(f"{TEXT[LANG]['unsupported_format']} {ext}")


def is_valid_hex(color: str) -> bool:
    """Check if a string is a valid hex color."""
    return isinstance(color, str) and re.fullmatch(r"#(?:[0-9a-fA-F]{3}){1,2}", color)


def generate_random_color() -> tuple:
    """Generate a visually pleasing random HSV→RGB color."""
    h = np.random.rand()
    s = 0.7
    v = 0.9
    return matplotlib.colors.hsv_to_rgb((h, s, v))


def get_domain_color(domain_name: str, color_map: dict, user_color=None) -> tuple:
    """Return color for the domain name.

    Priority:
    1) Use user-defined hex color if valid.
    2) Use cached color if exists.
    3) Otherwise generate random HSV color.

    Args:
        domain_name (str)
        color_map (dict)
        user_color (str|None)

    Returns:
        tuple: (r, g, b)
    """
    if domain_name in color_map:
        return color_map[domain_name]

    if user_color and is_valid_hex(user_color):
        color_map[domain_name] = matplotlib.colors.to_rgb(user_color)
    else:
        if user_color:
            logger.warning(f"{TEXT[LANG]['invalid_color']} '{domain_name}': {user_color}. "
                           f"{TEXT[LANG]['random_color']}")
        color_map[domain_name] = generate_random_color()

    return color_map[domain_name]


def get_text_color(background_rgb: tuple) -> str:
    """Choose white or black text based on background brightness."""
    r, g, b = background_rgb[:3]
    brightness = 0.299 * r + 0.587 * g + 0.114 * b
    return "black" if brightness > 0.5 else "white"


def get_auto_figsize(num_proteins: int, max_length: int):
    """Auto-calculate figsize and DPI for optimal layout.

    Args:
        num_proteins (int)
        max_length (int)

    Returns:
        (figsize tuple, dpi int)
    """
    height_per_item = 0.35
    min_height = 3
    max_height = 100
    dpi = 300

    if num_proteins > 5000:
        max_height, dpi = 650, 100
    elif num_proteins > 4000:
        max_height, dpi = 500, 130
    elif num_proteins > 3000:
        max_height, dpi = 400, 160
    elif num_proteins > 2000:
        max_height, dpi = 300, 210
    elif num_proteins > 1000:
        max_height, dpi = 200, 300

    fig_height = min(max(num_proteins * height_per_item, min_height), max_height)
    fig_width = max(10, min(50, max_length / 100))

    return (fig_width, fig_height), dpi


# ============================================================
#                      Plotting Function
# ============================================================

def draw_proteins(df: pd.DataFrame, output_name: str, show_labels=True):
    """Main rendering function.

    Args:
        df (pd.DataFrame)
        output_name (str)
        show_labels (bool)
    """

    # Extract unique protein info
    protein_info = (
        df.drop_duplicates(subset="protein_id", keep="first")[["protein_id", "length"]]
          .set_index("protein_id")
          .reindex(df["protein_id"].unique())
          .reset_index()
    )

    num_proteins = len(protein_info)
    max_length = protein_info["length"].max()

    # Auto size
    figsize, dpi = get_auto_figsize(num_proteins, max_length)
    fig, ax = plt.subplots(figsize=figsize)

    logger.info(f"{TEXT[LANG]['total_proteins']} {num_proteins}")
    logger.info(f"{TEXT[LANG]['max_length']} {max_length}")
    logger.info(f"{TEXT[LANG]['fig_size']} {figsize}, DPI: {dpi}")

    color_map = {}
    drawn_metadata = []

    # --- Plot ---
    for idx, row in protein_info.iterrows():
        pid = row["protein_id"]
        length = row["length"]
        y = num_proteins - idx  # Reverse vertically

        # Protein bar
        protein_rect = mpatches.Rectangle(
            (0, y - 0.125), length, 0.25,
            color="lightgray", zorder=1
        )
        ax.add_patch(protein_rect)

        # Protein ID text
        ax.text(-20, y, pid, ha="right", va="center", fontsize=16, zorder=3)

        # Domains
        domains = df[df["protein_id"] == pid]
        for _, d in domains.iterrows():
            user_color = d["color"] if ("color" in d and pd.notna(d["color"])) else None
            color = get_domain_color(d["domain_name"], color_map, user_color)

            rect = mpatches.Rectangle(
                (d["start"], y - 0.25),
                d["end"] - d["start"],
                0.5,
                color=color,
                zorder=2
            )
            ax.add_patch(rect)

            if show_labels:
                ax.text(
                    (d["start"] + d["end"]) / 2,
                    y,
                    d["domain_name"],
                    ha="center",
                    va="center",
                    fontsize=8,
                    color=get_text_color(color),
                    zorder=3
                )

            drawn_metadata.append({
                "protein_id": pid,
                "domain_name": d["domain_name"],
                "start": d["start"],
                "end": d["end"],
                "length": length,
                "color": matplotlib.colors.to_hex(color)
            })

    # --- Axis setup ---
    ax.set_xlim(-200, max_length + 50)
    ax.set_ylim(0, num_proteins + 1)
    ax.set_yticks([])
    ax.tick_params(axis="x", labelsize=16)
    ax.set_xlabel(f"{TEXT[LANG]['xlabel']}", fontsize=18)
    ax.set_title(f"{TEXT[LANG]['plot_title']}", fontsize=24)

    # --- Legend ---
    legend_patches = [mpatches.Patch(color=color, label=domain)
                      for domain, color in sorted(color_map.items())]

    ax.legend(
        handles=legend_patches,
        title=f"{TEXT[LANG]['legend_title']}",
        bbox_to_anchor=(1.01, 1),
        loc="upper left",
        fontsize="medium",
        title_fontsize="medium"
    )

    # Save image
    plt.tight_layout()
    output_png = f"{output_name}.png"
    plt.savefig(output_png, dpi=dpi)
    plt.close()

    # Save metadata TSV
    output_tsv = f"{output_name}.tsv"
    pd.DataFrame(drawn_metadata).to_csv(output_tsv, sep="\t", index=False)

    logger.info("--------------------------------------------------------")
    logger.info(f"{TEXT[LANG]['done']}")
    logger.info(f"{TEXT[LANG]['image_saved']} {output_png}")
    logger.info(f"{TEXT[LANG]['tsv_saved']} {output_tsv}")
    logger.info("--------------------------------------------------------")


# ============================================================
#                      CLI Main
# ============================================================

def main():
    load_language_config()
    parser = argparse.ArgumentParser(description="Draw Protein Domain Architecture")
    parser.add_argument("-i", required=True, help=f"{TEXT[LANG]['arg_input']}")
    parser.add_argument("-o", default=None, help=f"{TEXT[LANG]['arg_output']}")
    parser.add_argument("--no-labels", action="store_true", help=f"{TEXT[LANG]['arg_no_labels']}")
    parser.add_argument("-v", "--version", action="version", version=f"%(prog)s {__version__}")

    args = parser.parse_args()

    df = read_input_file(args.i)

    # Determine output name
    base_name = os.path.splitext(args.i)[0]
    base_name = base_name.split("__")[0]
    output_name = args.o if args.o else base_name
    output_name = output_name.replace(".png", "").replace(".jpg", "")
    output_name = f"{output_name}__{int(time.time())}"

    draw_proteins(df, output_name, show_labels=not args.no_labels)


if __name__ == "__main__":
    main()
