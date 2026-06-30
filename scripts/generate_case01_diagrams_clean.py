
from __future__ import annotations

from pathlib import Path

import matplotlib

# 终端运行时使用 Agg，避免弹出绘图窗口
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
PHASE_FONT_SIZE = 11
ROW_TITLE_FONT_SIZE = 11
BOX_TITLE_FONT_SIZE = 9.7
BOX_TEXT_FONT_SIZE = 8.0
LANE_TITLE_FONT_SIZE = 10.5
NOTE_FONT_SIZE = 8.5

BOX_EDGE_WIDTH = 1.4
ARROW_WIDTH = 1.4
ARROW_HEAD_SIZE = 13

COLORS = {
    "background": "#F7F9FC",
    "text": "#1F2937",
    "muted": "#667085",
    "line": "#748094",

    "member": "#DCEEFF",
    "member_edge": "#3B82C4",

    "portal": "#DDF5E5",
    "portal_edge": "#2F8F57",

    "clinic": "#E8E2FF",
    "clinic_edge": "#7864B5",

    "backend": "#FFF0CC",
    "backend_edge": "#B47B14",

    "failure": "#FFE0E0",
    "failure_edge": "#C65D5D",

    "success": "#DDF4E6",

    "phase_1": "#EEF5FF",
    "phase_2": "#F6F2FF",
    "phase_3": "#F2FAF4",
    "phase_4": "#FFF8EF",
    "phase_5": "#FFF1F1",

    "lane_member": "#EEF5FF",
    "lane_member_portal": "#F5F2FF",
    "lane_clinic_staff": "#F1FAF4",
    "lane_clinic_portal": "#FFF8EF",
    "lane_backend": "#FFF3E8",
    "lane_external": "#F5F6F8",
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

    body_exists = bool(body.strip())
    title_y = y + h * (0.65 if body_exists else 0.50)

    ax.text(
        x + w / 2,
        title_y,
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

    if body_exists:
        ax.text(
            x + w / 2,
            y + h * 0.28,
            body,
            ha="center",
            va="center",
            fontsize=body_size,
            color=COLORS["muted"],
            family=FONT_FAMILY,
            linespacing=1.15,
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
    """绘制横平竖直的折线箭头，避免斜线交叉。"""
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


def add_phase_header(ax, x: float, y: float, w: float, label: str, color: str) -> None:
    patch = FancyBboxPatch(
        (x, y),
        w,
        0.62,
        boxstyle="round,pad=0.01,rounding_size=0.06",
        linewidth=0.8,
        edgecolor="#CBD2DB",
        facecolor=color,
        zorder=1,
    )
    ax.add_patch(patch)
    ax.text(
        x + w / 2,
        y + 0.31,
        label,
        ha="center",
        va="center",
        fontsize=PHASE_FONT_SIZE,
        fontweight="bold",
        color=COLORS["text"],
        family=FONT_FAMILY,
        zorder=2,
    )


def add_lane(ax, y: float, h: float, title: str, facecolor: str) -> None:
    patch = FancyBboxPatch(
        (0.45, y),
        31.0,
        h,
        boxstyle="round,pad=0.01,rounding_size=0.05",
        linewidth=0.8,
        edgecolor="#D3D9E2",
        facecolor=facecolor,
        zorder=0,
    )
    ax.add_patch(patch)

    ax.text(
        0.68,
        y + h - 0.18,
        title,
        ha="left",
        va="top",
        fontsize=LANE_TITLE_FONT_SIZE,
        fontweight="bold",
        color=COLORS["text"],
        family=FONT_FAMILY,
        zorder=5,
    )


# ============================================================
# 3. 工整版 Customer Journey
# ============================================================

def draw_customer_journey_clean() -> None:
    fig, ax = plt.subplots(figsize=(19, 11))
    fig.patch.set_facecolor(COLORS["background"])
    ax.set_facecolor(COLORS["background"])
    ax.set_xlim(0, 19)
    ax.set_ylim(0, 12)
    ax.axis("off")

    ax.text(
        0.55,
        11.45,
        "Case 01 — Member Healthcare Service Customer Journey",
        fontsize=TITLE_FONT_SIZE,
        fontweight="bold",
        color=COLORS["text"],
        family=FONT_FAMILY,
    )
    ax.text(
        0.55,
        11.05,
        "A structured journey from plan purchase to clinic consultation and service history",
        fontsize=SUBTITLE_FONT_SIZE,
        color=COLORS["muted"],
        family=FONT_FAMILY,
    )

    left_label_w = 1.55
    start_x = 2.15
    gap = 0.16
    phase_w = 3.18

    phase_specs = [
        ("1. Purchase & Account", COLORS["phase_1"]),
        ("2. Member Access", COLORS["phase_2"]),
        ("3. Clinic Registration", COLORS["phase_3"]),
        ("4. Eligibility & Consultation", COLORS["phase_4"]),
        ("5. Result & History", COLORS["phase_5"]),
    ]

    phase_xs = []
    for i, (label, color) in enumerate(phase_specs):
        x = start_x + i * (phase_w + gap)
        phase_xs.append(x)
        add_phase_header(ax, x, 9.95, phase_w, label, color)

    # 三行背景
    row_specs = [
        (7.55, 1.85, "Member / Staff Action", "#FBFCFE"),
        (5.20, 1.85, "Platform / Backend", "#FBFCFE"),
        (2.85, 1.85, "Outcome", "#FBFCFE"),
    ]

    for y, h, title, color in row_specs:
        patch = FancyBboxPatch(
            (0.45, y),
            17.95,
            h,
            boxstyle="round,pad=0.01,rounding_size=0.05",
            linewidth=0.8,
            edgecolor="#D6DBE3",
            facecolor=color,
            zorder=0,
        )
        ax.add_patch(patch)
        ax.text(
            0.68,
            y + h / 2,
            title,
            ha="left",
            va="center",
            fontsize=ROW_TITLE_FONT_SIZE,
            fontweight="bold",
            color=COLORS["text"],
            family=FONT_FAMILY,
        )

    # 阶段一
    x = phase_xs[0]
    add_box(ax, x + 0.20, 8.05, 1.25, 0.88, "Buy Plan", "", COLORS["member"], COLORS["member_edge"])
    add_box(ax, x + 1.70, 8.05, 1.25, 0.88, "Complete\nPayment", "", COLORS["member"], COLORS["member_edge"])
    add_arrow(ax, (x + 1.45, 8.49), (x + 1.70, 8.49))

    add_box(ax, x + 0.45, 5.67, 2.25, 0.95, "Create Member Account", "After successful purchase", COLORS["portal"], COLORS["portal_edge"])
    add_box(ax, x + 0.45, 3.30, 2.25, 0.95, "Account Confirmed", "Member can access portal", COLORS["success"], COLORS["portal_edge"])
    add_arrow(ax, (x + 1.58, 8.05), (x + 1.58, 6.62))
    add_arrow(ax, (x + 1.58, 5.67), (x + 1.58, 4.25))

    # 阶段二
    x = phase_xs[1]
    add_box(ax, x + 0.22, 8.05, 1.22, 0.88, "Log In", "", COLORS["member"], COLORS["member_edge"])
    add_box(ax, x + 1.70, 8.05, 1.22, 0.88, "Open QR\nPage", "", COLORS["member"], COLORS["member_edge"])
    add_arrow(ax, (x + 1.44, 8.49), (x + 1.70, 8.49))

    add_box(ax, x + 0.22, 5.67, 1.22, 0.95, "Authenticate", "Validate member", COLORS["portal"], COLORS["portal_edge"])
    add_box(ax, x + 1.70, 5.67, 1.22, 0.95, "Display QR", "Linked to member", COLORS["portal"], COLORS["portal_edge"])
    add_arrow(ax, (x + 0.83, 8.05), (x + 0.83, 6.62))
    add_arrow(ax, (x + 2.31, 8.05), (x + 2.31, 6.62))

    add_box(ax, x + 0.45, 3.30, 2.25, 0.95, "Ready for Clinic Registration", "", COLORS["success"], COLORS["portal_edge"])
    add_arrow(ax, (x + 2.31, 5.67), (x + 2.31, 4.25))

    # 阶段三
    x = phase_xs[2]
    add_box(ax, x + 0.18, 8.05, 1.30, 0.88, "Present QR", "", COLORS["member"], COLORS["member_edge"])
    add_box(ax, x + 1.68, 8.05, 1.30, 0.88, "Clinic Scans\nQR", "", COLORS["clinic"], COLORS["clinic_edge"])
    add_arrow(ax, (x + 1.48, 8.49), (x + 1.68, 8.49))

    add_box(ax, x + 0.18, 5.87, 1.30, 0.72, "Select Insurer", "", COLORS["clinic"], COLORS["clinic_edge"])
    add_box(ax, x + 1.68, 5.87, 1.30, 0.72, "Select Service", "", COLORS["clinic"], COLORS["clinic_edge"])
    add_box(ax, x + 0.18, 5.05, 1.30, 0.72, "Select Doctor", "", COLORS["clinic"], COLORS["clinic_edge"])
    add_box(ax, x + 1.68, 5.05, 1.30, 0.72, "Select Benefit", "", COLORS["clinic"], COLORS["clinic_edge"])
    add_arrow(ax, (x + 2.33, 8.05), (x + 2.33, 6.59))

    add_box(ax, x + 0.45, 3.30, 2.25, 0.95, "Eligibility Request Ready", "", COLORS["success"], COLORS["portal_edge"])
    add_arrow(ax, (x + 1.58, 5.05), (x + 1.58, 4.25))

    # 阶段四
    x = phase_xs[3]
    add_box(ax, x + 0.20, 8.05, 1.30, 0.88, "Submit\nEligibility", "API 1", COLORS["clinic"], COLORS["clinic_edge"])
    add_box(ax, x + 1.70, 8.05, 1.30, 0.88, "Doctor\nConsultation", "", COLORS["clinic"], COLORS["clinic_edge"])

    add_box(ax, x + 0.20, 5.67, 1.30, 0.95, "Process API 1", "MCC backend", COLORS["backend"], COLORS["backend_edge"])
    add_box(ax, x + 1.70, 5.67, 1.30, 0.95, "Return Result", "Eligible / failed", COLORS["backend"], COLORS["backend_edge"])
    add_arrow(ax, (x + 0.85, 8.05), (x + 0.85, 6.62))
    add_arrow(ax, (x + 1.50, 6.14), (x + 1.70, 6.14))
    add_arrow(ax, (x + 2.35, 5.67), (x + 2.35, 4.25))
    add_arrow(ax, (x + 2.35, 4.25), (x + 2.35, 8.05), label="Eligible", label_xy=(x + 2.75, 4.80))

    add_box(ax, x + 0.45, 3.30, 2.25, 0.95, "Consultation Completed", "", COLORS["success"], COLORS["portal_edge"])

    # 失败分支放在阶段四下方，不跨越其他阶段
    add_box(ax, x + 0.45, 1.45, 2.25, 0.88, "Support Verification", "Check issue and retry", COLORS["failure"], COLORS["failure_edge"])
    add_poly_arrow(
        ax,
        [(x + 1.35, 5.67), (x + 1.35, 2.33)],
        color=COLORS["failure_edge"],
        label="Failed",
        label_xy=(x + 1.72, 2.75),
    )
    add_poly_arrow(
        ax,
        [(x + 2.70, 1.89), (x + 3.05, 1.89), (x + 3.05, 6.14), (x + 3.00, 6.14)],
        color=COLORS["failure_edge"],
        dashed=True,
        label="Retry",
        label_xy=(x + 3.32, 4.00),
    )

    # 阶段五
    x = phase_xs[4]
    add_box(ax, x + 0.20, 8.05, 1.30, 0.88, "Submit Result", "API 2", COLORS["clinic"], COLORS["clinic_edge"])
    add_box(ax, x + 1.70, 8.05, 1.30, 0.88, "View History", "", COLORS["member"], COLORS["member_edge"])

    add_box(ax, x + 0.20, 5.67, 1.30, 0.95, "Process API 2", "MCC backend", COLORS["backend"], COLORS["backend_edge"])
    add_box(ax, x + 1.70, 5.67, 1.30, 0.95, "Update Usage\nRecord", "", COLORS["portal"], COLORS["portal_edge"])
    add_arrow(ax, (x + 0.85, 8.05), (x + 0.85, 6.62))
    add_arrow(ax, (x + 1.50, 6.14), (x + 1.70, 6.14))
    add_arrow(ax, (x + 2.35, 5.67), (x + 2.35, 8.05))

    add_box(ax, x + 0.45, 3.30, 2.25, 0.95, "Service Record Available", "", COLORS["success"], COLORS["portal_edge"])
    add_arrow(ax, (x + 2.35, 5.67), (x + 1.58, 4.25))

    ax.text(
        0.65,
        0.55,
        "All names, organisations, identifiers, plans and service records shown here are synthetic.",
        fontsize=NOTE_FONT_SIZE,
        color=COLORS["muted"],
        family=FONT_FAMILY,
    )

    png = OUTPUT_DIR / "case01_customer_journey_clean.png"
    svg = OUTPUT_DIR / "case01_customer_journey_clean.svg"

    plt.tight_layout()
    fig.savefig(png, dpi=FIGURE_DPI, bbox_inches="tight")
    fig.savefig(svg, bbox_inches="tight")
    plt.close(fig)

    print(f"Created: {png}")
    print(f"Created: {svg}")


# ============================================================
# 4. 工整版 Swimlane
# ============================================================

def draw_swimlane_clean() -> None:
    fig, ax = plt.subplots(figsize=(24, 13))
    fig.patch.set_facecolor(COLORS["background"])
    ax.set_facecolor(COLORS["background"])
    ax.set_xlim(0, 32)
    ax.set_ylim(0, 15)
    ax.axis("off")

    ax.text(
        0.55,
        14.45,
        "Case 01 — Member Healthcare Service Swimlane",
        fontsize=TITLE_FONT_SIZE,
        fontweight="bold",
        color=COLORS["text"],
        family=FONT_FAMILY,
    )
    ax.text(
        0.55,
        14.05,
        "A structured role-and-system view with aligned stages and orthogonal connectors",
        fontsize=SUBTITLE_FONT_SIZE,
        color=COLORS["muted"],
        family=FONT_FAMILY,
    )

    # 阶段标题，统一列宽
    stage_headers = [
        (1.20, 2.40, "1. Purchase"),
        (3.85, 2.50, "2. Account"),
        (6.60, 2.50, "3. Member Access"),
        (9.35, 2.75, "4. QR Registration"),
        (12.35, 5.20, "5. Service Selection"),
        (17.80, 4.10, "6. Eligibility · API 1"),
        (22.15, 2.75, "7. Consultation"),
        (25.15, 3.65, "8. Result · API 2"),
        (29.05, 2.10, "9. History"),
    ]

    stage_colors = [
        COLORS["phase_1"],
        COLORS["phase_1"],
        COLORS["phase_2"],
        COLORS["phase_3"],
        COLORS["phase_3"],
        COLORS["phase_4"],
        COLORS["phase_4"],
        COLORS["phase_5"],
        COLORS["phase_5"],
    ]

    for (x, w, label), color in zip(stage_headers, stage_colors):
        add_phase_header(ax, x, 12.95, w, label, color)

    # 泳道
    lanes = [
        (10.90, 1.55, "Member", COLORS["lane_member"]),
        (8.90, 1.55, "Member Portal", COLORS["lane_member_portal"]),
        (6.90, 1.55, "Clinic Staff / Doctor", COLORS["lane_clinic_staff"]),
        (4.90, 1.55, "Clinic Portal", COLORS["lane_clinic_portal"]),
        (2.90, 1.55, "MCC Backend", COLORS["lane_backend"]),
        (0.90, 1.55, "External Eligibility API", COLORS["lane_external"]),
    ]

    for y, h, title, color in lanes:
        add_lane(ax, y, h, title, color)

    # Member
    add_box(ax, 1.55, 11.20, 1.75, 0.85, "Buy Plan", "", COLORS["member"], COLORS["member_edge"])
    add_box(ax, 4.15, 11.20, 1.75, 0.85, "Complete Payment", "", COLORS["member"], COLORS["member_edge"])
    add_box(ax, 6.95, 11.20, 1.75, 0.85, "Log In", "", COLORS["member"], COLORS["member_edge"])
    add_box(ax, 9.75, 11.20, 1.75, 0.85, "Open QR Page", "", COLORS["member"], COLORS["member_edge"])
    add_box(ax, 29.25, 11.20, 1.65, 0.85, "View History", "", COLORS["member"], COLORS["member_edge"])

    # Member portal
    add_box(ax, 4.15, 9.20, 1.75, 0.85, "Create Account", "", COLORS["portal"], COLORS["portal_edge"])
    add_box(ax, 6.95, 9.20, 1.75, 0.85, "Authenticate", "", COLORS["portal"], COLORS["portal_edge"])
    add_box(ax, 9.75, 9.20, 1.75, 0.85, "Display QR Code", "", COLORS["portal"], COLORS["portal_edge"])
    add_box(ax, 29.25, 9.20, 1.65, 0.85, "Display Record", "", COLORS["portal"], COLORS["portal_edge"])

    # Clinic staff / doctor
    add_box(ax, 9.75, 7.20, 1.75, 0.85, "Scan QR Code", "", COLORS["clinic"], COLORS["clinic_edge"])
    add_box(ax, 12.65, 7.45, 1.75, 0.65, "Select Insurer", "", COLORS["clinic"], COLORS["clinic_edge"], title_size=8.8)
    add_box(ax, 14.55, 7.45, 1.75, 0.65, "Select Service", "", COLORS["clinic"], COLORS["clinic_edge"], title_size=8.8)
    add_box(ax, 12.65, 6.72, 1.75, 0.65, "Select Doctor", "", COLORS["clinic"], COLORS["clinic_edge"], title_size=8.8)
    add_box(ax, 14.55, 6.72, 1.75, 0.65, "Select Benefit", "", COLORS["clinic"], COLORS["clinic_edge"], title_size=8.8)
    add_box(ax, 22.55, 7.20, 1.95, 0.85, "Doctor Consultation", "", COLORS["clinic"], COLORS["clinic_edge"])

    # Clinic portal
    add_box(ax, 9.75, 5.20, 1.75, 0.85, "Load Member", "", COLORS["portal"], COLORS["portal_edge"])
    add_box(ax, 18.20, 5.20, 1.95, 0.85, "Submit Eligibility", "API 1", COLORS["portal"], COLORS["portal_edge"])
    add_box(ax, 25.55, 5.20, 1.95, 0.85, "Submit Result", "API 2", COLORS["portal"], COLORS["portal_edge"])

    # MCC backend
    add_box(ax, 18.20, 3.20, 1.95, 0.85, "Receive API 1", "", COLORS["backend"], COLORS["backend_edge"])
    add_box(ax, 20.35, 3.20, 1.35, 0.85, "Send Request", "", COLORS["backend"], COLORS["backend_edge"], title_size=8.6)
    add_box(ax, 25.55, 3.20, 1.95, 0.85, "Process API 2", "", COLORS["backend"], COLORS["backend_edge"])
    add_box(ax, 27.75, 3.20, 1.95, 0.85, "Update Usage Record", "", COLORS["portal"], COLORS["portal_edge"], title_size=8.6)
    add_box(ax, 22.55, 3.20, 1.95, 0.85, "Support Verification", "Failed case", COLORS["failure"], COLORS["failure_edge"])

    # External API
    add_box(ax, 18.20, 1.20, 1.95, 0.85, "Check Eligibility", "", COLORS["backend"], COLORS["backend_edge"])
    add_box(ax, 20.35, 1.20, 1.35, 0.85, "Return Result", "", COLORS["backend"], COLORS["backend_edge"], title_size=8.6)

    # 同泳道水平箭头
    add_arrow(ax, (3.30, 11.63), (4.15, 11.63))
    add_arrow(ax, (5.90, 11.63), (6.95, 11.63))
    add_arrow(ax, (8.70, 11.63), (9.75, 11.63))

    add_arrow(ax, (12.40, 7.77), (12.65, 7.77))
    add_arrow(ax, (14.40, 7.77), (14.55, 7.77))
    add_arrow(ax, (13.53, 7.45), (13.53, 7.37))
    add_arrow(ax, (14.40, 7.05), (14.55, 7.05))

    add_arrow(ax, (20.15, 3.63), (20.35, 3.63))
    add_arrow(ax, (20.15, 1.63), (20.35, 1.63))
    add_arrow(ax, (27.50, 3.63), (27.75, 3.63))

    # 垂直流转，全部对齐到相同阶段列
    add_arrow(ax, (5.03, 11.20), (5.03, 10.05))
    add_arrow(ax, (7.83, 11.20), (7.83, 10.05))
    add_arrow(ax, (10.63, 11.20), (10.63, 10.05))
    add_arrow(ax, (10.63, 9.20), (10.63, 8.05))
    add_arrow(ax, (10.63, 7.20), (10.63, 6.05))

    # Load member → service selection
    add_poly_arrow(
        ax,
        [(11.50, 5.63), (12.05, 5.63), (12.05, 7.05), (12.65, 7.05)],
    )

    # Benefit → API 1
    add_poly_arrow(
        ax,
        [(16.30, 7.05), (17.20, 7.05), (17.20, 5.63), (18.20, 5.63)],
    )

    # API 1 → MCC → External API → MCC
    add_arrow(ax, (19.18, 5.20), (19.18, 4.05))
    add_arrow(ax, (21.03, 3.20), (21.03, 2.05))
    add_poly_arrow(
        ax,
        [(21.03, 1.20), (21.03, 0.72), (19.18, 0.72), (19.18, 1.20)],
        label="response",
        label_xy=(20.10, 0.52),
    )

    # Eligible → Consultation
    add_poly_arrow(
        ax,
        [(21.70, 3.63), (22.05, 3.63), (22.05, 7.63), (22.55, 7.63)],
        label="Eligible",
        label_xy=(22.18, 5.65),
    )

    # Failed → Support → Retry
    add_poly_arrow(
        ax,
        [(21.70, 3.35), (22.10, 3.35), (22.10, 3.63), (22.55, 3.63)],
        color=COLORS["failure_edge"],
        label="Failed",
        label_xy=(22.25, 3.02),
    )
    add_poly_arrow(
        ax,
        [(23.53, 3.20), (23.53, 2.55), (19.18, 2.55), (19.18, 3.20)],
        color=COLORS["failure_edge"],
        dashed=True,
        label="Retry",
        label_xy=(21.35, 2.35),
    )

    # Consultation → API 2 → usage record → history
    add_poly_arrow(
        ax,
        [(24.50, 7.63), (25.10, 7.63), (25.10, 5.63), (25.55, 5.63)],
    )
    add_arrow(ax, (26.53, 5.20), (26.53, 4.05))
    add_arrow(ax, (29.70, 3.63), (30.08, 3.63))
    add_poly_arrow(
        ax,
        [(29.70, 3.63), (30.08, 3.63), (30.08, 9.20)],
    )
    add_arrow(ax, (30.08, 10.05), (30.08, 11.20))

    ax.text(
        0.68,
        0.35,
        "Key rule: select doctor before benefit; complete eligibility before consultation; update usage history only after API 2 is processed.",
        fontsize=NOTE_FONT_SIZE,
        color=COLORS["muted"],
        family=FONT_FAMILY,
    )

    png = OUTPUT_DIR / "case01_member_service_swimlane_clean.png"
    svg = OUTPUT_DIR / "case01_member_service_swimlane_clean.svg"

    plt.tight_layout()
    fig.savefig(png, dpi=FIGURE_DPI, bbox_inches="tight")
    fig.savefig(svg, bbox_inches="tight")
    plt.close(fig)

    print(f"Created: {png}")
    print(f"Created: {svg}")


def main() -> None:
    draw_customer_journey_clean()
    draw_swimlane_clean()
    print("Clean Case 01 diagrams generated successfully.")


if __name__ == "__main__":
    main()
