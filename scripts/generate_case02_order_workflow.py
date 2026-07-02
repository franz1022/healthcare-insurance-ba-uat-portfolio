
from __future__ import annotations

from pathlib import Path

import matplotlib

# 终端运行时使用 Agg，避免弹出窗口
matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Polygon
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

    "decision": "#FFF3D6",
    "decision_edge": "#A66B00",

    "active": "#DCEEFF",
    "active_edge": "#3B82C4",

    "pending": "#E8E2FF",
    "pending_edge": "#7864B5",

    "history": "#DDF5E5",
    "history_edge": "#2F8F57",

    "export": "#FFF0CC",
    "export_edge": "#B47B14",

    "result": "#EAF4EA",
    "result_edge": "#4F7A55",

    "lane_1": "#EEF4FB",
    "lane_2": "#F8F5FF",
    "lane_3": "#F2FAF4",
    "lane_4": "#FFF8EF",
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
        linespacing=1.1,
        zorder=4,
    )

    if has_body:
        ax.text(
            x + w / 2,
            y + h * 0.27,
            body,
            ha="center",
            va="center",
            fontsize=body_size,
            color=COLORS["muted"],
            family=FONT_FAMILY,
            linespacing=1.15,
            zorder=4,
        )


def add_diamond(
    ax,
    cx: float,
    cy: float,
    w: float,
    h: float,
    text: str,
    facecolor: str = "#FFF3D6",
    edgecolor: str = "#A66B00",
) -> None:
    """绘制判断节点。"""
    points = [
        (cx, cy + h / 2),
        (cx + w / 2, cy),
        (cx, cy - h / 2),
        (cx - w / 2, cy),
    ]
    patch = Polygon(
        points,
        closed=True,
        facecolor=facecolor,
        edgecolor=edgecolor,
        linewidth=BOX_EDGE_WIDTH,
        zorder=3,
    )
    ax.add_patch(patch)

    ax.text(
        cx,
        cy,
        text,
        ha="center",
        va="center",
        fontsize=BOX_TITLE_FONT_SIZE,
        fontweight="bold",
        color=COLORS["text"],
        family=FONT_FAMILY,
        linespacing=1.1,
        zorder=4,
    )


def add_arrow(
    ax,
    start: tuple[float, float],
    end: tuple[float, float],
    color: str = "#748094",
    dashed: bool = False,
    label: str | None = None,
    label_xy: tuple[float, float] | None = None,
) -> None:
    """绘制直线箭头。"""
    arrow = FancyArrowPatch(
        start,
        end,
        arrowstyle="-|>",
        mutation_scale=ARROW_HEAD_SIZE,
        linewidth=ARROW_WIDTH,
        color=color,
        linestyle="--" if dashed else "-",
        shrinkA=2,
        shrinkB=2,
        zorder=2,
    )
    ax.add_patch(arrow)

    if label and label_xy:
        ax.text(
            label_xy[0],
            label_xy[1],
            label,
            ha="center",
            va="center",
            fontsize=NOTE_FONT_SIZE,
            color=COLORS["muted"],
            family=FONT_FAMILY,
            bbox={
                "boxstyle": "round,pad=0.14",
                "facecolor": COLORS["background"],
                "edgecolor": "none",
                "alpha": 0.96,
            },
            zorder=5,
        )


def add_poly_arrow(
    ax,
    points: list[tuple[float, float]],
    color: str = "#748094",
    dashed: bool = False,
    label: str | None = None,
    label_xy: tuple[float, float] | None = None,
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
        edgecolor=color,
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
        color=color,
        linestyle="--" if dashed else "-",
        shrinkA=0,
        shrinkB=2,
        zorder=2,
    )
    ax.add_patch(arrow)

    if label and label_xy:
        ax.text(
            label_xy[0],
            label_xy[1],
            label,
            ha="center",
            va="center",
            fontsize=NOTE_FONT_SIZE,
            color=COLORS["muted"],
            family=FONT_FAMILY,
            bbox={
                "boxstyle": "round,pad=0.14",
                "facecolor": COLORS["background"],
                "edgecolor": "none",
                "alpha": 0.96,
            },
            zorder=5,
        )


def add_section_band(
    ax,
    x: float,
    y: float,
    w: float,
    h: float,
    title: str,
    facecolor: str,
) -> None:
    """绘制纵向阶段背景。"""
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
# 3. Case 02 工整版流程图
# ============================================================

def draw_case02_order_workflow() -> None:
    fig, ax = plt.subplots(figsize=(21, 11))
    fig.patch.set_facecolor(COLORS["background"])
    ax.set_facecolor(COLORS["background"])
    ax.set_xlim(0, 21)
    ax.set_ylim(0, 12)
    ax.axis("off")

    ax.text(
        0.55,
        11.45,
        "Case 02 — Order Status & Auto-Hide Workflow",
        fontsize=TITLE_FONT_SIZE,
        fontweight="bold",
        color=COLORS["text"],
        family=FONT_FAMILY,
    )
    ax.text(
        0.55,
        11.05,
        "Current working queues exclude previous-year unpaid orders while History retains full traceability",
        fontsize=SUBTITLE_FONT_SIZE,
        color=COLORS["muted"],
        family=FONT_FAMILY,
    )

    # 四个纵向阶段区
    add_section_band(ax, 0.55, 1.15, 4.10, 9.15, "1. Load Order", COLORS["lane_1"])
    add_section_band(ax, 4.90, 1.15, 5.10, 9.15, "2. Apply Visibility Rule", COLORS["lane_2"])
    add_section_band(ax, 10.25, 1.15, 5.35, 9.15, "3. Route to Portal View", COLORS["lane_3"])
    add_section_band(ax, 15.85, 1.15, 4.60, 9.15, "4. Action & Export", COLORS["lane_4"])

    # 1. Load Order
    add_box(
        ax, 1.25, 7.85, 2.70, 1.15,
        "Open Order Management",
        "Load order ID, year and status",
        COLORS["source"], COLORS["source_edge"]
    )

    add_box(
        ax, 1.25, 5.85, 2.70, 1.15,
        "Read Order Attributes",
        "Order year · status · action state",
        COLORS["source"], COLORS["source_edge"]
    )

    add_arrow(ax, (2.60, 7.85), (2.60, 7.00))

    # 2. Apply Visibility Rule
    add_diamond(
        ax, 7.45, 7.80, 3.15, 1.75,
        "Current\noperating year?"
    )

    add_diamond(
        ax, 7.45, 4.80, 3.15, 1.75,
        "Current order\nstatus?"
    )

    add_poly_arrow(
        ax,
        [(3.95, 6.42), (5.20, 6.42), (5.20, 7.80), (5.88, 7.80)]
    )

    add_arrow(
        ax,
        (7.45, 6.92),
        (7.45, 5.68),
        label="Yes",
        label_xy=(7.82, 6.28)
    )

    # Previous year → history
    add_poly_arrow(
        ax,
        [(9.03, 7.80), (9.55, 7.80), (9.55, 3.10), (11.00, 3.10)],
        label="No",
        label_xy=(9.50, 8.15)
    )

    # 3. Route to Portal View
    add_box(
        ax, 10.90, 7.80, 3.70, 1.05,
        "Active Orders",
        "Current year · Active / Processing",
        COLORS["active"], COLORS["active_edge"]
    )

    add_box(
        ax, 10.90, 5.45, 3.70, 1.05,
        "Pending Payment",
        "Current year · Pending Payment",
        COLORS["pending"], COLORS["pending_edge"]
    )

    add_box(
        ax, 10.90, 2.55, 3.70, 1.10,
        "History Orders",
        "Previous year or completed / cancelled",
        COLORS["history"], COLORS["history_edge"]
    )

    # Status decision branches
    add_poly_arrow(
        ax,
        [(9.03, 4.80), (9.70, 4.80), (9.70, 8.33), (10.90, 8.33)],
        label="Active / Processing",
        label_xy=(10.10, 8.68)
    )

    add_poly_arrow(
        ax,
        [(9.03, 4.80), (10.00, 4.80), (10.00, 5.98), (10.90, 5.98)],
        label="Pending Payment",
        label_xy=(10.15, 5.18)
    )

    add_poly_arrow(
        ax,
        [(7.45, 3.92), (7.45, 3.10), (10.90, 3.10)],
        label="Paid / Completed / Cancelled",
        label_xy=(8.95, 3.45)
    )

    # 4. Action & Export
    add_box(
        ax, 16.35, 7.80, 3.55, 1.05,
        "Actionable",
        "Open detail and perform valid action",
        COLORS["active"], COLORS["active_edge"]
    )

    add_box(
        ax, 16.35, 5.45, 3.55, 1.05,
        "Checkout / Retry",
        "Allowed only for current pending order",
        COLORS["pending"], COLORS["pending_edge"]
    )

    add_box(
        ax, 16.35, 2.55, 3.55, 1.10,
        "Read-Only History",
        "No checkout or processing action",
        COLORS["history"], COLORS["history_edge"]
    )

    add_arrow(ax, (14.60, 8.33), (16.35, 8.33))
    add_arrow(ax, (14.60, 5.98), (16.35, 5.98))
    add_arrow(ax, (14.60, 3.10), (16.35, 3.10))

    # Export rule：作为独立业务规则展示，不再用多条虚线连接，
    # 避免箭头穿过其他流程框。
    add_box(
        ax, 6.00, 1.45, 9.05, 0.95,
        "Export Rule",
        "Selected view + date rule + status filter + search filter = exported order set",
        COLORS["export"], COLORS["export_edge"],
        title_size=9.8,
        body_size=8.2
    )

    # Final outcome
    add_box(
        ax, 0.95, 0.25, 19.10, 0.60,
        "Expected Outcome",
        "Current working queues remain actionable and clean; previous-year unpaid records stay traceable in History; exports follow the same visibility rules.",
        COLORS["result"], COLORS["result_edge"],
        title_size=9.5,
        body_size=8.0,
        radius=0.08
    )

    ax.text(
        0.70,
        0.05,
        "All order records, dates, statuses, amounts and identifiers shown in this diagram are synthetic.",
        fontsize=NOTE_FONT_SIZE,
        color=COLORS["muted"],
        family=FONT_FAMILY,
    )

    png = OUTPUT_DIR / "case02_order_status_workflow.png"
    svg = OUTPUT_DIR / "case02_order_status_workflow.svg"

    plt.tight_layout()
    fig.savefig(png, dpi=FIGURE_DPI, bbox_inches="tight")
    fig.savefig(svg, bbox_inches="tight")
    plt.close(fig)

    print(f"Created: {png}")
    print(f"Created: {svg}")
    print("Case 02 order workflow generated successfully.")


if __name__ == "__main__":
    draw_case02_order_workflow()
