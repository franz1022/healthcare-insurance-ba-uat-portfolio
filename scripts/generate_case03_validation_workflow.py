from __future__ import annotations

from pathlib import Path

import matplotlib

# 终端运行时不弹出窗口
matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
from matplotlib.path import Path as MplPath
from matplotlib.patches import PathPatch


# ============================================================
# 0. 输出路径
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[1]
OUTPUT_DIR = BASE_DIR / "diagrams"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# ============================================================
# 1. 可集中修改的样式参数
# ============================================================

FIGURE_DPI = 180
FONT_FAMILY = "DejaVu Sans"

TITLE_FONT_SIZE = 22
SUBTITLE_FONT_SIZE = 11
SECTION_FONT_SIZE = 11
BOX_TITLE_FONT_SIZE = 10
BOX_TEXT_FONT_SIZE = 8.5
NOTE_FONT_SIZE = 8.5

BOX_EDGE_WIDTH = 1.4
ARROW_WIDTH = 1.4
ARROW_HEAD_SIZE = 13

COLORS = {
    "background": "#F7F9FC",
    "text": "#1F2937",
    "muted": "#667085",
    "line": "#748094",

    "source": "#E8EEF7",
    "source_edge": "#4B6B8A",

    "prepare": "#EDE9FE",
    "prepare_edge": "#7655B5",

    "payment": "#DCEEFF",
    "payment_edge": "#3B82C4",

    "account": "#DDF5E5",
    "account_edge": "#2F8F57",

    "field": "#FFF0CC",
    "field_edge": "#B47B14",

    "classify": "#FDE2E2",
    "classify_edge": "#B54848",

    "output": "#EAF4EA",
    "output_edge": "#4F7A55",

    "stage_1": "#EEF4FB",
    "stage_2": "#F7F4FF",
    "stage_3": "#F4FAF6",
    "stage_4": "#FFF7EF",
    "stage_5": "#F3F8F3",
}


# ============================================================
# 2. 通用函数
# ============================================================

def add_box(
    ax,
    x: float,
    y: float,
    w: float,
    h: float,
    title: str,
    body: str = "",
    facecolor: str = "#FFFFFF",
    edgecolor: str = "#4B5563",
    title_size: float = BOX_TITLE_FONT_SIZE,
    body_size: float = BOX_TEXT_FONT_SIZE,
    radius: float = 0.12,
) -> None:
    """绘制圆角步骤框。"""
    patch = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle=f"round,pad=0.02,rounding_size={radius}",
        linewidth=BOX_EDGE_WIDTH,
        edgecolor=edgecolor,
        facecolor=facecolor,
        zorder=3,
    )
    ax.add_patch(patch)

    has_body = bool(body.strip())
    ax.text(
        x + w / 2,
        y + h * (0.64 if has_body else 0.50),
        title,
        ha="center",
        va="center",
        fontsize=title_size,
        fontweight="bold",
        color=COLORS["text"],
        family=FONT_FAMILY,
        linespacing=1.08,
        zorder=4,
    )

    if has_body:
        ax.text(
            x + w / 2,
            y + h * 0.26,
            body,
            ha="center",
            va="center",
            fontsize=body_size,
            color=COLORS["muted"],
            family=FONT_FAMILY,
            linespacing=1.14,
            zorder=4,
        )


def add_arrow(
    ax,
    start: tuple[float, float],
    end: tuple[float, float],
    color: str | None = None,
    dashed: bool = False,
) -> None:
    """绘制直线箭头。"""
    arrow = FancyArrowPatch(
        start,
        end,
        arrowstyle="-|>",
        mutation_scale=ARROW_HEAD_SIZE,
        linewidth=ARROW_WIDTH,
        color=color or COLORS["line"],
        linestyle="--" if dashed else "-",
        shrinkA=2,
        shrinkB=2,
        zorder=2,
    )
    ax.add_patch(arrow)


def add_poly_arrow(
    ax,
    points: list[tuple[float, float]],
    color: str | None = None,
    dashed: bool = False,
) -> None:
    """绘制横平竖直折线箭头。"""
    vertices = [points[0]]
    codes = [MplPath.MOVETO]

    for point in points[1:]:
        vertices.append(point)
        codes.append(MplPath.LINETO)

    path = MplPath(vertices, codes)

    line = PathPatch(
        path,
        fill=False,
        linewidth=ARROW_WIDTH,
        edgecolor=color or COLORS["line"],
        linestyle="--" if dashed else "-",
        capstyle="round",
        joinstyle="round",
        zorder=1,
    )
    ax.add_patch(line)

    arrow = FancyArrowPatch(
        points[-2],
        points[-1],
        arrowstyle="-|>",
        mutation_scale=ARROW_HEAD_SIZE,
        linewidth=ARROW_WIDTH,
        color=color or COLORS["line"],
        linestyle="--" if dashed else "-",
        shrinkA=0,
        shrinkB=2,
        zorder=2,
    )
    ax.add_patch(arrow)


def add_section_band(
    ax,
    x: float,
    y: float,
    w: float,
    h: float,
    title: str,
    facecolor: str,
) -> None:
    """绘制阶段背景区。"""
    patch = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle="round,pad=0.01,rounding_size=0.05",
        linewidth=0.8,
        edgecolor="#D3D9E2",
        facecolor=facecolor,
        zorder=0,
    )
    ax.add_patch(patch)

    ax.text(
        x + 0.18,
        y + h - 0.18,
        title,
        ha="left",
        va="top",
        fontsize=SECTION_FONT_SIZE,
        fontweight="bold",
        color=COLORS["text"],
        family=FONT_FAMILY,
        zorder=5,
    )


# ============================================================
# 3. Case 03 数据验证流程图
# ============================================================

def draw_case03_validation_workflow() -> None:
    fig, ax = plt.subplots(figsize=(22, 11))
    fig.patch.set_facecolor(COLORS["background"])
    ax.set_facecolor(COLORS["background"])
    ax.set_xlim(0, 22)
    ax.set_ylim(0, 12)
    ax.axis("off")

    ax.text(
        0.55,
        11.45,
        "Case 03 — Operations Data Validation Workflow",
        fontsize=TITLE_FONT_SIZE,
        fontweight="bold",
        color=COLORS["text"],
        family=FONT_FAMILY,
    )
    ax.text(
        0.55,
        11.05,
        "Synthetic healthcare operations data is checked, classified and converted into a traceable Excel exception report",
        fontsize=SUBTITLE_FONT_SIZE,
        color=COLORS["muted"],
        family=FONT_FAMILY,
    )

    # 五个纵向阶段区
    add_section_band(ax, 0.55, 1.15, 3.75, 9.15, "1. Input Data", COLORS["stage_1"])
    add_section_band(ax, 4.55, 1.15, 3.45, 9.15, "2. Prepare Data", COLORS["stage_2"])
    add_section_band(ax, 8.25, 1.15, 5.10, 9.15, "3. Apply Validation Rules", COLORS["stage_3"])
    add_section_band(ax, 13.60, 1.15, 3.45, 9.15, "4. Classify Results", COLORS["stage_4"])
    add_section_band(ax, 17.30, 1.15, 4.15, 9.15, "5. Report & Review", COLORS["stage_5"])

    # 1. Input Data
    add_box(
        ax, 1.05, 7.95, 2.75, 1.05,
        "Payment Records",
        "60 synthetic operational rows",
        COLORS["source"], COLORS["source_edge"]
    )
    add_box(
        ax, 1.05, 5.45, 2.75, 1.05,
        "Reference Masters",
        "Agreed fee · clinic · doctor",
        COLORS["source"], COLORS["source_edge"]
    )
    add_box(
        ax, 1.05, 2.95, 2.75, 1.05,
        "Other Validation Data",
        "Account scenarios · OCR fields",
        COLORS["source"], COLORS["source_edge"]
    )

    # 2. Prepare Data
    add_box(
        ax, 5.05, 7.50, 2.45, 1.25,
        "Load Workbook",
        "Detect the real header row",
        COLORS["prepare"], COLORS["prepare_edge"]
    )
    add_box(
        ax, 5.05, 4.95, 2.45, 1.25,
        "Standardise Values",
        "Trim text · parse dates · convert numbers",
        COLORS["prepare"], COLORS["prepare_edge"]
    )
    add_box(
        ax, 5.05, 2.40, 2.45, 1.25,
        "Build Lookups",
        "Fee key · clinic · doctor · duplicates",
        COLORS["prepare"], COLORS["prepare_edge"]
    )

    # input bus
    add_poly_arrow(ax, [(3.80, 8.48), (4.35, 8.48), (4.35, 8.13), (5.05, 8.13)])
    add_poly_arrow(ax, [(3.80, 5.98), (4.35, 5.98), (4.35, 8.13), (5.05, 8.13)])
    add_poly_arrow(ax, [(3.80, 3.48), (4.35, 3.48), (4.35, 8.13), (5.05, 8.13)])

    add_arrow(ax, (6.28, 7.50), (6.28, 6.20))
    add_arrow(ax, (6.28, 4.95), (6.28, 3.65))

    # 3. Validation modules
    add_box(
        ax, 8.85, 7.80, 3.85, 1.15,
        "Payment Validation",
        "Duplicates · master matching · fee · GM / Non-GM",
        COLORS["payment"], COLORS["payment_edge"]
    )
    add_box(
        ax, 8.85, 5.25, 3.85, 1.15,
        "Account Verification",
        "Login · registration · gender · record found",
        COLORS["account"], COLORS["account_edge"]
    )
    add_box(
        ax, 8.85, 2.70, 3.85, 1.15,
        "Master-Field Comparison",
        "Exact · normalised · mismatch · missing",
        COLORS["field"], COLORS["field_edge"]
    )

    # prepare to validation bus
    add_poly_arrow(ax, [(7.50, 3.03), (8.15, 3.03), (8.15, 8.38), (8.85, 8.38)])
    add_poly_arrow(ax, [(8.15, 5.83), (8.85, 5.83)])
    add_poly_arrow(ax, [(8.15, 3.28), (8.85, 3.28)])

    # 4. Classify Results
    add_box(
        ax, 14.10, 7.55, 2.45, 1.25,
        "Record Status",
        "OK or Need Check",
        COLORS["classify"], COLORS["classify_edge"]
    )
    add_box(
        ax, 14.10, 4.95, 2.45, 1.25,
        "Exception Detail",
        "Rule ID · severity · reason",
        COLORS["classify"], COLORS["classify_edge"]
    )
    add_box(
        ax, 14.10, 2.35, 2.45, 1.25,
        "Summary Metrics",
        "Counts · pass rate · fee difference",
        COLORS["classify"], COLORS["classify_edge"]
    )

    # validation to classify bus
    add_poly_arrow(ax, [(12.70, 8.38), (13.35, 8.38), (13.35, 8.18), (14.10, 8.18)])
    add_poly_arrow(ax, [(12.70, 5.83), (13.35, 5.83), (13.35, 5.58), (14.10, 5.58)])
    add_poly_arrow(ax, [(12.70, 3.28), (13.35, 3.28), (13.35, 2.98), (14.10, 2.98)])

    # 5. Report
    add_box(
        ax, 17.85, 7.70, 3.05, 1.20,
        "Generated Excel Report",
        "Validation · exceptions · summaries",
        COLORS["output"], COLORS["output_edge"]
    )
    add_box(
        ax, 17.85, 5.00, 3.05, 1.20,
        "Dashboard Review",
        "KPIs · charts · validation conclusion",
        COLORS["output"], COLORS["output_edge"]
    )
    add_box(
        ax, 17.85, 2.30, 3.05, 1.20,
        "Operational Follow-Up",
        "Correct source data and rerun validation",
        COLORS["output"], COLORS["output_edge"]
    )

    add_arrow(ax, (16.55, 8.18), (17.85, 8.30))
    add_arrow(ax, (16.55, 5.58), (17.85, 5.60))
    add_arrow(ax, (16.55, 2.98), (17.85, 2.90))

    # bottom metrics summary
    add_box(
        ax, 4.10, 0.22, 13.80, 0.68,
        "Synthetic Validation Result",
        "60 payment records · 46 OK · 14 Need Check · 18 exception items · 0 account mismatches · 3 master-field issues",
        COLORS["output"], COLORS["output_edge"],
        title_size=9.5,
        body_size=8.2,
        radius=0.08,
    )

    ax.text(
        0.70,
        0.05,
        "All records, identifiers, fees, account outcomes and validation findings shown here are synthetic.",
        fontsize=NOTE_FONT_SIZE,
        color=COLORS["muted"],
        family=FONT_FAMILY,
    )

    png_path = OUTPUT_DIR / "case03_operations_validation_workflow.png"
    svg_path = OUTPUT_DIR / "case03_operations_validation_workflow.svg"

    plt.tight_layout()
    fig.savefig(png_path, dpi=FIGURE_DPI, bbox_inches="tight")
    fig.savefig(svg_path, bbox_inches="tight")
    plt.close(fig)

    print(f"Created: {png_path}")
    print(f"Created: {svg_path}")
    print("Case 03 validation workflow generated successfully.")


if __name__ == "__main__":
    draw_case03_validation_workflow()
