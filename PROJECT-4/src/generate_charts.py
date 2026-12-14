"""Phase 3: Generate the 5 approved visualizations from data/orders_prepared.csv.

Follows Project 4 visualization standards: zero-based axes, restrained palette,
direct labels, minimal chartjunk, action titles, explicit metric definitions,
and no sensitive customer/shipping fields.
"""

from pathlib import Path
import textwrap
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_ROOT / "data" / "orders_prepared.csv"
CHARTS_DIR = PROJECT_ROOT / "outputs" / "charts"

ACCENT_BLUE = "#1D4ED8"
ACCENT_RED = "#B91C1C"
NEUTRAL_SLATE = "#94A3B8"
TEXT_DARK = "#1E293B"
TEXT_MUTED = "#475569"

STATUS_ORDER = ["Delivered", "Shipped", "Pending", "Returned", "Cancelled"]
STATUS_COLORS = {
    "Delivered": "#0072B2",  # Blue (Okabe-Ito)
    "Shipped": "#56B4E9",    # Sky blue
    "Pending": "#E69F00",    # Amber
    "Returned": "#D55E00",   # Vermilion
    "Cancelled": "#64748B",  # Slate
}
STATUS_HATCHES = {
    "Delivered": "",
    "Shipped": "//",
    "Pending": "..",
    "Returned": "xx",
    "Cancelled": "\\\\",
}

BASE_FOOTNOTE = (
    "Source: Dataset for Data Analytics.xlsx (prepared n = 1,200 orders, "
    "2023-01-01 to 2025-06-30). TotalPrice = Quantity × UnitPrice "
    "(recorded gross order value, not recognized revenue)."
)


def configure_matplotlib() -> None:
    """Apply consistent, clean styling across all figures."""
    plt.rcParams.update(
        {
            "figure.facecolor": "white",
            "axes.facecolor": "white",
            "axes.edgecolor": "#CBD5E1",
            "axes.linewidth": 0.8,
            "axes.labelcolor": TEXT_DARK,
            "xtick.color": TEXT_MUTED,
            "ytick.color": TEXT_DARK,
            "font.family": "sans-serif",
            "font.sans-serif": ["Segoe UI", "Arial", "DejaVu Sans"],
            "font.size": 10,
            "savefig.dpi": 200,
        }
    )


def style_axes(ax: plt.Axes, grid_axis: str = "x") -> None:
    """Remove top/right spines and keep subtle gridlines only on the value axis."""
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(False)
    if grid_axis in ("x", "y"):
        ax.grid(axis=grid_axis, linestyle="--", alpha=0.3, color="#CBD5E1")
        ax.set_axisbelow(True)


def finalize_figure(
    fig: plt.Figure,
    title: str,
    subtitle: str,
    footnote: str,
    output_path: Path,
) -> None:
    """Add title, subtitle, and footnote, then save and close the figure."""
    fig.text(
        0.06,
        0.95,
        title,
        fontsize=13,
        fontweight="bold",
        color=TEXT_DARK,
        ha="left",
        va="top",
    )
    fig.text(
        0.06,
        0.90,
        subtitle,
        fontsize=9.5,
        color=TEXT_MUTED,
        ha="left",
        va="top",
    )
    wrapped_footnote = textwrap.fill(footnote, width=120)
    fig.text(
        0.06,
        0.02,
        wrapped_footnote,
        fontsize=8,
        color=TEXT_MUTED,
        ha="left",
        va="bottom",
    )
    fig.subplots_adjust(left=0.18, right=0.94, top=0.82, bottom=0.19)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, facecolor="white")
    plt.close(fig)


def plot_order_status_breakdown(df: pd.DataFrame) -> pd.DataFrame:
    """Q1: Ranked horizontal bar chart of OrderStatus counts & recorded gross value."""
    summary = (
        df.groupby("OrderStatus", as_index=False)
        .agg(Orders=("OrderID", "count"), GrossValue=("TotalPrice", "sum"))
        .sort_values("Orders", ascending=True)
        .reset_index(drop=True)
    )
    total_orders = int(summary["Orders"].sum())
    summary["OrderSharePct"] = summary["Orders"] / total_orders * 100.0

    cancel_return_orders = int(
        summary.loc[
            summary["OrderStatus"].isin(["Cancelled", "Returned"]), "Orders"
        ].sum()
    )
    cancel_return_pct = cancel_return_orders / total_orders * 100.0

    colors = [
        ACCENT_RED if s in ("Cancelled", "Returned") else NEUTRAL_SLATE
        for s in summary["OrderStatus"]
    ]

    fig, ax = plt.subplots(figsize=(9.5, 5.2))
    bars = ax.barh(summary["OrderStatus"], summary["Orders"], color=colors, height=0.58)
    style_axes(ax, grid_axis="x")
    ax.set_xlim(0, summary["Orders"].max() * 1.38)
    ax.set_xlabel("Number of Recorded Orders (Count)")

    for bar, row in zip(bars, summary.itertuples()):
        ax.text(
            bar.get_width() + 5,
            bar.get_y() + bar.get_height() / 2,
            f"{row.Orders} ({row.OrderSharePct:.1f}%)  |  Value: {row.GrossValue:,.0f}",
            va="center",
            ha="left",
            fontsize=9,
            color=TEXT_DARK,
            fontweight="bold" if row.OrderStatus in ("Cancelled", "Returned") else "normal",
        )

    title = (
        f"Cancelled & Returned Orders Account for {cancel_return_pct:.1f}% "
        f"({cancel_return_orders:,} of {total_orders:,}) of All Recorded Orders"
    )
    subtitle = (
        "Order count and recorded gross order value (TotalPrice) by OrderStatus; "
        "denominator = 1,200 total orders"
    )
    finalize_figure(
        fig,
        title,
        subtitle,
        BASE_FOOTNOTE + " Statuses are not combined into recognized revenue.",
        CHARTS_DIR / "order_status_breakdown.png",
    )
    return summary.sort_values("Orders", ascending=False).reset_index(drop=True)


def plot_quarterly_order_trend(df: pd.DataFrame) -> pd.DataFrame:
    """Q2: Line chart of quarterly recorded gross order value (2023Q1–2025Q2)."""
    all_quarters = pd.period_range(
        df["Date"].min().to_period("Q"),
        df["Date"].max().to_period("Q"),
        freq="Q",
    ).astype(str)

    summary = (
        df.groupby("OrderQuarter", as_index=False)
        .agg(Orders=("OrderID", "count"), GrossValue=("TotalPrice", "sum"))
        .set_index("OrderQuarter")
        .reindex(all_quarters, fill_value=0)
        .rename_axis("OrderQuarter")
        .reset_index()
    )

    peak_idx = summary["GrossValue"].idxmax()
    low_idx = summary["GrossValue"].idxmin()
    peak_q = summary.loc[peak_idx, "OrderQuarter"]
    peak_v = summary.loc[peak_idx, "GrossValue"]
    low_q = summary.loc[low_idx, "OrderQuarter"]
    low_v = summary.loc[low_idx, "GrossValue"]

    fig, ax = plt.subplots(figsize=(10, 5.2))
    x = range(len(summary))
    ax.plot(
        x,
        summary["GrossValue"],
        color=ACCENT_BLUE,
        linewidth=2.4,
        marker="o",
        markersize=6,
    )
    style_axes(ax, grid_axis="y")
    ax.set_ylim(0, summary["GrossValue"].max() * 1.22)
    ax.yaxis.set_major_formatter(mticker.StrMethodFormatter("{x:,.0f}"))
    ax.set_xticks(list(x))
    ax.set_xticklabels(summary["OrderQuarter"], rotation=0)
    ax.set_xlabel("Order Quarter (2025 covers Q1–Q2 only; 0 quarters with missing data)")
    ax.set_ylabel("Recorded Gross Order Value (TotalPrice)")

    for idx, row in summary.iterrows():
        is_key = idx in (0, peak_idx, low_idx, len(summary) - 1)
        offset_y = 6500 if idx != low_idx else -13000
        ax.text(
            idx,
            row["GrossValue"] + offset_y,
            f"{row['GrossValue']:,.0f}\n(n={row['Orders']})",
            ha="center",
            va="bottom" if offset_y > 0 else "top",
            fontsize=8.2,
            fontweight="bold" if is_key else "normal",
            color=ACCENT_BLUE if is_key else TEXT_MUTED,
        )

    title = (
        f"Quarterly Recorded Order Value Peaked in {peak_q} ({peak_v:,.0f}) "
        f"and Troughed in {low_q} ({low_v:,.0f})"
    )
    subtitle = (
        "Quarterly sum of TotalPrice and order count (n) across all 10 observed "
        "quarters (2023Q1–2025Q2), zero-based y-axis"
    )
    fig.subplots_adjust(left=0.11, right=0.96, top=0.82, bottom=0.20)
    fig.text(0.06, 0.95, title, fontsize=13, fontweight="bold", color=TEXT_DARK, va="top")
    fig.text(0.06, 0.90, subtitle, fontsize=9.5, color=TEXT_MUTED, va="top")
    fig.text(
        0.06,
        0.02,
        textwrap.fill(BASE_FOOTNOTE + " 2025 includes H1 (Q1–Q2) only.", width=120),
        fontsize=8,
        color=TEXT_MUTED,
        va="bottom",
    )
    CHARTS_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(CHARTS_DIR / "quarterly_order_trend.png", facecolor="white")
    plt.close(fig)
    return summary


def plot_product_performance_status_mix(df: pd.DataFrame) -> pd.DataFrame:
    """Q3: Stacked horizontal bar chart of TotalPrice by Product and OrderStatus."""
    pivot = (
        df.pivot_table(
            index="Product",
            columns="OrderStatus",
            values="TotalPrice",
            aggfunc="sum",
            fill_value=0.0,
        )
        .reindex(columns=STATUS_ORDER, fill_value=0.0)
    )
    totals = (
        df.groupby("Product")
        .agg(Orders=("OrderID", "count"), Units=("Quantity", "sum"), GrossValue=("TotalPrice", "sum"))
    )
    summary = pivot.join(totals).sort_values("GrossValue", ascending=True)

    top_prod = summary.index[-1]
    top_val = summary["GrossValue"].iloc[-1]
    low_prod = summary.index[0]
    low_val = summary["GrossValue"].iloc[0]

    fig, ax = plt.subplots(figsize=(10.5, 5.6))
    left_vals = pd.Series(0.0, index=summary.index)

    for status in STATUS_ORDER:
        vals = summary[status]
        ax.barh(
            summary.index,
            vals,
            left=left_vals,
            color=STATUS_COLORS[status],
            hatch=STATUS_HATCHES[status],
            edgecolor="white",
            linewidth=0.6,
            height=0.6,
            label=status,
        )
        left_vals = left_vals + vals

    style_axes(ax, grid_axis="x")
    ax.set_xlim(0, summary["GrossValue"].max() * 1.24)
    ax.xaxis.set_major_formatter(mticker.StrMethodFormatter("{x:,.0f}"))
    ax.set_xlabel("Recorded Gross Order Value (TotalPrice)")

    for y_pos, (prod, row) in enumerate(summary.iterrows()):
        ax.text(
            row["GrossValue"] + 2500,
            y_pos,
            f"{row['GrossValue']:,.0f} ({int(row['Orders'])} orders, {int(row['Units'])} units)",
            va="center",
            ha="left",
            fontsize=8.8,
            color=TEXT_DARK,
            fontweight="bold" if prod in (top_prod, low_prod) else "normal",
        )

    ax.legend(
        title="OrderStatus",
        loc="upper center",
        bbox_to_anchor=(0.5, 1.09),
        ncol=5,
        frameon=False,
        fontsize=8.5,
        title_fontsize=8.5,
    )

    title = (
        f"{top_prod} ({top_val:,.0f}) and Printer Lead Recorded Gross Order Value; "
        f"{low_prod} Trails ({low_val:,.0f})"
    )
    subtitle = (
        "Total recorded gross order value (TotalPrice) by Product, segmented by "
        "OrderStatus (color + pattern)"
    )
    finalize_figure(
        fig,
        title,
        subtitle,
        BASE_FOOTNOTE + " Status segments are descriptive and not causal.",
        CHARTS_DIR / "product_performance_status_mix.png",
    )
    return summary.sort_values("GrossValue", ascending=False).reset_index()


def plot_referral_source_performance(df: pd.DataFrame) -> pd.DataFrame:
    """Q4: Ranked horizontal bar chart of recorded gross order value by ReferralSource."""
    summary = (
        df.groupby("ReferralSource", as_index=False)
        .agg(Orders=("OrderID", "count"), GrossValue=("TotalPrice", "sum"))
        .sort_values("GrossValue", ascending=True)
        .reset_index(drop=True)
    )
    total_val = summary["GrossValue"].sum()
    summary["ValueSharePct"] = summary["GrossValue"] / total_val * 100.0

    top_src = summary.iloc[-1]["ReferralSource"]
    top_val = summary.iloc[-1]["GrossValue"]
    low_src = summary.iloc[0]["ReferralSource"]
    low_val = summary.iloc[0]["GrossValue"]

    colors = [
        ACCENT_BLUE if s == top_src else NEUTRAL_SLATE
        for s in summary["ReferralSource"]
    ]

    fig, ax = plt.subplots(figsize=(9.5, 5.0))
    bars = ax.barh(summary["ReferralSource"], summary["GrossValue"], color=colors, height=0.56)
    style_axes(ax, grid_axis="x")
    ax.set_xlim(0, summary["GrossValue"].max() * 1.32)
    ax.xaxis.set_major_formatter(mticker.StrMethodFormatter("{x:,.0f}"))
    ax.set_xlabel("Recorded Gross Order Value (TotalPrice)")

    for bar, row in zip(bars, summary.itertuples()):
        ax.text(
            bar.get_width() + 3000,
            bar.get_y() + bar.get_height() / 2,
            f"{row.GrossValue:,.0f} ({row.ValueSharePct:.1f}%)  |  n={row.Orders}",
            va="center",
            ha="left",
            fontsize=9,
            color=TEXT_DARK,
            fontweight="bold" if row.ReferralSource == top_src else "normal",
        )

    title = (
        f"{top_src} Drives the Highest Recorded Order Value ({top_val:,.0f}), "
        f"Ahead of {low_src} ({low_val:,.0f})"
    )
    subtitle = (
        "Recorded gross order value (TotalPrice) and order count (n) by ReferralSource; "
        f"denominator = {total_val:,.2f}"
    )
    finalize_figure(
        fig,
        title,
        subtitle,
        BASE_FOOTNOTE + " Descriptive channel share only; no spend or ROI data available.",
        CHARTS_DIR / "referral_source_performance.png",
    )
    return summary.sort_values("GrossValue", ascending=False).reset_index(drop=True)


def plot_payment_method_aov(df: pd.DataFrame) -> pd.DataFrame:
    """Q5: Ranked horizontal bar chart of Average Recorded Order Value by PaymentMethod."""
    summary = (
        df.groupby("PaymentMethod", as_index=False)
        .agg(
            Orders=("OrderID", "count"),
            GrossValue=("TotalPrice", "sum"),
            AOV=("TotalPrice", "mean"),
        )
        .sort_values("AOV", ascending=True)
        .reset_index(drop=True)
    )

    top_pm = summary.iloc[-1]["PaymentMethod"]
    top_aov = summary.iloc[-1]["AOV"]
    low_pm = summary.iloc[0]["PaymentMethod"]
    low_aov = summary.iloc[0]["AOV"]

    colors = [
        ACCENT_BLUE if pm == top_pm else NEUTRAL_SLATE
        for pm in summary["PaymentMethod"]
    ]

    fig, ax = plt.subplots(figsize=(9.5, 5.0))
    bars = ax.barh(summary["PaymentMethod"], summary["AOV"], color=colors, height=0.56)
    style_axes(ax, grid_axis="x")
    ax.set_xlim(0, summary["AOV"].max() * 1.32)
    ax.xaxis.set_major_formatter(mticker.StrMethodFormatter("{x:,.0f}"))
    ax.set_xlabel("Average Recorded Order Value (SUM(TotalPrice) / COUNT(OrderID))")

    for bar, row in zip(bars, summary.itertuples()):
        ax.text(
            bar.get_width() + 14,
            bar.get_y() + bar.get_height() / 2,
            f"{row.AOV:,.2f}  |  n={row.Orders} (Total: {row.GrossValue:,.0f})",
            va="center",
            ha="left",
            fontsize=9,
            color=TEXT_DARK,
            fontweight="bold" if row.PaymentMethod == top_pm else "normal",
        )

    title = (
        f"{top_pm} Shows the Highest Average Recorded Order Value ({top_aov:,.2f}) "
        f"vs. {low_pm} ({low_aov:,.2f})"
    )
    subtitle = (
        "Average recorded gross order value (TotalPrice / OrderCount) and order count (n) "
        "across all 1,200 orders"
    )
    finalize_figure(
        fig,
        title,
        subtitle,
        BASE_FOOTNOTE + " Descriptive association only; does not establish causation.",
        CHARTS_DIR / "payment_method_aov.png",
    )
    return summary.sort_values("AOV", ascending=False).reset_index(drop=True)


def main() -> None:
    """Load prepared data, generate all 5 approved charts, and print verification tables."""
    configure_matplotlib()
    df = pd.read_csv(DATA_PATH, parse_dates=["Date"])

    tables = {
        "order_status_breakdown.png": plot_order_status_breakdown(df),
        "quarterly_order_trend.png": plot_quarterly_order_trend(df),
        "product_performance_status_mix.png": plot_product_performance_status_mix(df),
        "referral_source_performance.png": plot_referral_source_performance(df),
        "payment_method_aov.png": plot_payment_method_aov(df),
    }

    for chart_name, tbl in tables.items():
        path = CHARTS_DIR / chart_name
        size_kb = path.stat().st_size / 1024.0
        print(f"\n=== {chart_name} ({size_kb:.1f} KB) ===")
        print(tbl.round(2).to_string(index=False))


if __name__ == "__main__":
    main()
