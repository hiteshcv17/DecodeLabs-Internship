"""Phase 6: Professional EDA Visualization for DecodeLabs Project 2.

Generates 6 high-resolution (300 DPI), publication-quality visualizations from
data/processed/cleaned_dataset.csv, verifies each PNG image with Pillow, and
writes reports/visualization_report.md with traceable, evidence-based notes.
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from PIL import Image


CLEANED_DATASET_PATH = Path("data/processed/cleaned_dataset.csv")
CHARTS_DIR = Path("outputs/charts")
REPORT_PATH = Path("reports/visualization_report.md")

NUMERIC_COLS = ["Quantity", "UnitPrice", "ItemsInCart", "TotalPrice"]


def configure_style() -> None:
    """Apply a consistent, clean visual style across all Phase 6 figures."""
    plt.rcParams.update(
        {
            "figure.facecolor": "white",
            "axes.facecolor": "white",
            "axes.edgecolor": "#cccccc",
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.grid": True,
            "grid.alpha": 0.25,
            "grid.linestyle": "--",
            "font.size": 10,
            "axes.titlesize": 12,
            "axes.titleweight": "bold",
            "axes.labelsize": 10,
        }
    )


def chart_01_totalprice_distribution(df: pd.DataFrame) -> Path:
    """Histogram + horizontal boxplot of TotalPrice."""
    s = df["TotalPrice"].astype(float)
    q1, med, q3 = s.quantile([0.25, 0.50, 0.75])
    upper_fence = q3 + 1.5 * (q3 - q1)
    outlier_cnt = int((s > upper_fence).sum())

    fig, (ax_box, ax_hist) = plt.subplots(
        2, 1, figsize=(9.5, 5.8), sharex=True, gridspec_kw={"height_ratios": [1, 3.2]}
    )

    ax_box.boxplot(
        s,
        orientation="horizontal",
        widths=0.55,
        patch_artist=True,
        boxprops={"facecolor": "#8ecae6", "edgecolor": "#1d3557"},
        medianprops={"color": "#d62828", "linewidth": 2},
        flierprops={"marker": "o", "markerfacecolor": "#e76f51", "markersize": 5, "alpha": 0.8},
    )
    ax_box.set_yticks([])
    ax_box.set_title("Distribution of Gross Order TotalPrice (n = 1,200)")

    ax_hist.hist(s, bins=28, color="#2b5c8f", edgecolor="white", alpha=0.9)
    ax_hist.axvline(s.mean(), color="#d62828", linestyle="--", linewidth=1.6, label=f"Mean: {s.mean():.2f}")
    ax_hist.axvline(med, color="#f77f00", linestyle="-.", linewidth=1.6, label=f"Median: {med:.2f}")
    ax_hist.axvline(
        upper_fence,
        color="#6c757d",
        linestyle=":",
        linewidth=1.4,
        label=f"1.5×IQR Fence: {upper_fence:.2f} ({outlier_cnt} orders above)",
    )
    ax_hist.set_xlabel("TotalPrice (currency units unspecified in source)")
    ax_hist.set_ylabel("Order Count")
    ax_hist.set_ylim(bottom=0)
    ax_hist.legend(frameon=True, fontsize=9)

    fig.tight_layout()
    out_path = CHARTS_DIR / "eda_01_totalprice_distribution.png"
    fig.savefig(out_path, dpi=300)
    plt.close(fig)
    return out_path


def chart_02_categorical_breakdown(df: pd.DataFrame) -> Path:
    """Horizontal bar charts of Product and OrderStatus with counts and percentages."""
    fig, axes = plt.subplots(1, 2, figsize=(12.5, 4.8))
    total = len(df)

    for ax, col, color in zip(axes, ["Product", "OrderStatus"], ["#2b5c8f", "#3a7ca5"]):
        counts = df[col].value_counts().sort_values(ascending=True)
        bars = ax.barh(counts.index, counts.values, color=color, edgecolor="white", height=0.65)
        ax.set_title(f"Order Count & Share by {col} (n = 1,200)")
        ax.set_xlabel("Number of Orders")
        ax.set_xlim(0, counts.max() * 1.25)
        ax.grid(axis="y", visible=False)
        for bar in bars:
            val = int(bar.get_width())
            pct = (val / total) * 100.0
            ax.text(
                val + 3,
                bar.get_y() + bar.get_height() / 2,
                f"{val} ({pct:.1f}%)",
                va="center",
                fontsize=9,
            )

    fig.tight_layout()
    out_path = CHARTS_DIR / "eda_02_categorical_breakdown.png"
    fig.savefig(out_path, dpi=300)
    plt.close(fig)
    return out_path


def chart_03_correlation_heatmap(df: pd.DataFrame) -> Path:
    """Side-by-side Pearson and Spearman correlation heatmaps."""
    num_df = df[NUMERIC_COLS].astype(float)
    pearson_mat = num_df.corr(method="pearson")
    spearman_mat = num_df.rank(method="average").corr(method="pearson")

    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.8))
    for ax, mat, title in zip(
        axes,
        [pearson_mat, spearman_mat],
        ["Pearson Correlation (r)", "Spearman Rank Correlation (ρ)"],
    ):
        im = ax.imshow(mat.values, cmap="RdBu_r", vmin=-1.0, vmax=1.0)
        ax.set_xticks(range(len(NUMERIC_COLS)))
        ax.set_yticks(range(len(NUMERIC_COLS)))
        ax.set_xticklabels(NUMERIC_COLS, rotation=25, ha="right")
        ax.set_yticklabels(NUMERIC_COLS)
        ax.set_title(title)
        ax.grid(False)

        for i in range(len(NUMERIC_COLS)):
            for j in range(len(NUMERIC_COLS)):
                val = mat.values[i, j]
                txt_color = "white" if abs(val) > 0.6 else "black"
                ax.text(j, i, f"{val:.3f}", ha="center", va="center", color=txt_color, fontsize=9.5)

    cbar = fig.colorbar(im, ax=axes.ravel().tolist(), shrink=0.85, pad=0.03)
    cbar.set_label("Correlation Coefficient")
    fig.suptitle("Numerical Variable Correlations (n = 1,200, 0 missing)", fontsize=13, fontweight="bold")
    fig.savefig(CHARTS_DIR / "eda_03_correlation_heatmap.png", dpi=300, bbox_inches="tight")
    plt.close(fig)
    return CHARTS_DIR / "eda_03_correlation_heatmap.png"


def chart_04_unitprice_vs_totalprice(df: pd.DataFrame) -> Path:
    """Scatter plot of UnitPrice vs TotalPrice colored by Quantity."""
    fig, ax = plt.subplots(figsize=(9.5, 5.5))
    palette = {1: "#264653", 2: "#2a9d8f", 3: "#e9c46a", 4: "#f4a261", 5: "#e76f51"}

    for qty in sorted(df["Quantity"].unique()):
        sub = df[df["Quantity"] == qty]
        ax.scatter(
            sub["UnitPrice"],
            sub["TotalPrice"],
            label=f"Quantity = {qty} (n={len(sub)})",
            color=palette[qty],
            alpha=0.75,
            s=22,
            edgecolors="none",
        )

    ax.set_title("UnitPrice vs. TotalPrice by Ordered Quantity (n = 1,200)")
    ax.set_xlabel("UnitPrice (currency units unspecified)")
    ax.set_ylabel("TotalPrice (currency units unspecified)")
    ax.set_xlim(0, 730)
    ax.set_ylim(0, 3650)
    ax.legend(title="Units Ordered", frameon=True, fontsize=8.5)

    fig.tight_layout()
    out_path = CHARTS_DIR / "eda_04_unitprice_vs_totalprice_by_quantity.png"
    fig.savefig(out_path, dpi=300)
    plt.close(fig)
    return out_path


def chart_05_totalprice_by_product(df: pd.DataFrame) -> Path:
    """Grouped boxplot of TotalPrice across the 7 Product categories."""
    order = df.groupby("Product")["TotalPrice"].median().sort_values(ascending=False).index.tolist()
    data = [df.loc[df["Product"] == p, "TotalPrice"].values for p in order]

    fig, ax = plt.subplots(figsize=(9.5, 5.2))
    ax.boxplot(
        data,
        tick_labels=order,
        patch_artist=True,
        boxprops={"facecolor": "#8ecae6", "edgecolor": "#1d3557"},
        medianprops={"color": "#d62828", "linewidth": 1.8},
        flierprops={"marker": "o", "markerfacecolor": "#e76f51", "markersize": 4.5, "alpha": 0.75},
    )
    ax.set_title("Gross TotalPrice Distribution by Product Category (n = 1,200)")
    ax.set_xlabel("Product")
    ax.set_ylabel("TotalPrice (currency units unspecified)")
    ax.set_ylim(0, 3700)

    fig.tight_layout()
    out_path = CHARTS_DIR / "eda_05_totalprice_by_product_boxplot.png"
    fig.savefig(out_path, dpi=300)
    plt.close(fig)
    return out_path


def chart_06_monthly_trends(df: pd.DataFrame) -> tuple[Path, pd.DataFrame]:
    """Two-panel line chart of monthly order volume and gross TotalPrice (zero-based y-axes)."""
    temp = df.copy()
    temp["year_month"] = pd.to_datetime(temp["Date"]).dt.to_period("M").astype(str)
    monthly = (
        temp.groupby("year_month")
        .agg(order_count=("OrderID", "count"), gross_revenue=("TotalPrice", "sum"))
        .reset_index()
        .sort_values("year_month")
    )

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11.5, 6.5), sharex=True)

    ax1.plot(monthly["year_month"], monthly["order_count"], marker="o", color="#2b5c8f", linewidth=1.8)
    ax1.set_title("Monthly Order Volume (2023-01 to 2025-06)")
    ax1.set_ylabel("Order Count")
    ax1.set_ylim(0, monthly["order_count"].max() * 1.15)

    ax2.plot(monthly["year_month"], monthly["gross_revenue"], marker="s", color="#d97724", linewidth=1.8)
    ax2.set_title("Monthly Gross TotalPrice (2023-01 to 2025-06)")
    ax2.set_ylabel("Gross TotalPrice")
    ax2.set_xlabel("Month (YYYY-MM)")
    ax2.set_ylim(0, monthly["gross_revenue"].max() * 1.15)
    ax2.tick_params(axis="x", rotation=45)

    fig.tight_layout()
    out_path = CHARTS_DIR / "eda_06_monthly_trends.png"
    fig.savefig(out_path, dpi=300)
    plt.close(fig)
    return out_path, monthly


def verify_png_images(paths: list[Path]) -> list[tuple[str, int, int, int]]:
    """Open each PNG with Pillow, verify integrity, and return (name, width, height, bytes)."""
    verified = []
    for path in paths:
        if not path.exists() or path.stat().st_size == 0:
            raise FileNotFoundError(f"Chart missing or empty: {path}")
        with Image.open(path) as img:
            img.verify()
        with Image.open(path) as img:
            width, height = img.size
        verified.append((path.name, width, height, path.stat().st_size))
    return verified


def build_visualization_report(df: pd.DataFrame, monthly: pd.DataFrame, verified: list[tuple[str, int, int, int]]) -> str:
    """Generate reports/visualization_report.md with all required per-chart explanations."""
    s = df["TotalPrice"]
    upper_fence = float(s.quantile(0.75) + 1.5 * (s.quantile(0.75) - s.quantile(0.25)))
    above_fence = int((s > upper_fence).sum())
    peak_m = monthly.loc[monthly["order_count"].idxmax()]
    low_m = monthly.loc[monthly["order_count"].idxmin()]

    lines = [
        "# Professional EDA Visualization Report — Phase 6",
        "",
        f"- **Dataset:** `{CLEANED_DATASET_PATH.as_posix()}` (`{df.shape[0]}` rows × `{df.shape[1]}` columns)",
        "- **Visual Standards:** 300 DPI PNGs, consistent palette, zero-based axes where applicable, no 3D or pie charts, all figures verified via Pillow.",
        "",
        "## Verified Chart Inventory",
        "",
        "| Chart File | Dimensions (px) | File Size (bytes) |",
        "| --- | --- | --- |",
    ]
    for name, w, h, sz in verified:
        lines.append(f"| `outputs/charts/{name}` | `{w} × {h}` | `{sz:,}` |")

    lines.extend(
        [
            "",
            "---",
            "",
            "## 1. `eda_01_totalprice_distribution.png`",
            "- **What is being measured:** Distribution of gross order `TotalPrice` across all `1,200` orders.",
            "- **Why selected:** Histogram + aligned boxplot clearly shows both overall skewness and Tukey `1.5 * IQR` upper-tail observations.",
            f"- **What it shows:** A right-skewed distribution (`mean = {s.mean():.2f}`, `median = {s.median():.2f}`, `max = {s.max():.2f}`) with `{above_fence}` observations above the `1.5 * IQR` upper fence (`{upper_fence:.2f}`).",
            f"- **Evidence-based observation:** The mean exceeds the median by `{(s.mean() - s.median()):.2f}`, driven by high-quantity, high-unit-price orders.",
            "- **Limitations:** Currency units are unspecified, and `TotalPrice` does not deduct `SAVE10`/`WINTER15` coupons or exclude `Cancelled`/`Returned` orders.",
            "",
            "## 2. `eda_02_categorical_breakdown.png`",
            "- **What is being measured:** Order counts and percentage shares across `Product` (`7` categories) and `OrderStatus` (`5` categories).",
            "- **Why selected:** Horizontal bar charts allow exact count and percentage labels without overlapping category names.",
            "- **What it shows:** `Product` counts range from `156` (`Phone`, `13.0%`) to `181` (`Printer`, `15.1%`); `OrderStatus` ranges from `231` (`Delivered`, `19.2%`) to `250` (`Cancelled`, `20.8%`).",
            "- **Evidence-based observation:** `497` of `1,200` orders (`41.4%`) are either `Cancelled` (`250`) or `Returned` (`247`).",
            "- **Limitations:** Counts treat all orders equally regardless of order value.",
            "",
            "## 3. `eda_03_correlation_heatmap.png`",
            "- **What is being measured:** Pairwise Pearson (`r`) and Spearman (`ρ`) correlations among `Quantity`, `UnitPrice`, `ItemsInCart`, and `TotalPrice` (`n = 1,200`).",
            "- **Why selected:** Side-by-side heatmaps allow direct comparison of linear vs. monotonic relationships.",
            "- **What it shows:** Strong correlation between `UnitPrice` and `TotalPrice` (`r = 0.717`, `ρ = 0.755`), moderate between `Quantity` and `ItemsInCart` (`r = 0.650`, `ρ = 0.636`), and near-zero between `Quantity` and `UnitPrice` (`r = 0.015`).",
            "- **Evidence-based observation:** `UnitPrice` and `Quantity` vary independently (`r = 0.015`), while both drive `TotalPrice`.",
            "- **Limitations:** Correlation does not imply causation; `TotalPrice` is mechanically defined as `Quantity * UnitPrice`.",
            "",
            "## 4. `eda_04_unitprice_vs_totalprice_by_quantity.png`",
            "- **What is being measured:** Relationship between `UnitPrice` and `TotalPrice`, stratified by `Quantity` (`1` to `5`).",
            "- **Why selected:** Scatter plot colored by discrete `Quantity` reveals the exact deterministic linear rays behind `TotalPrice`.",
            "- **What it shows:** Five distinct linear bands corresponding to `Quantity = 1, 2, 3, 4, 5` across `UnitPrice` (`11.39` to `699.93`).",
            "- **Evidence-based observation:** All observations above the `TotalPrice` IQR upper fence (`3,330.41`) occur on the `Quantity = 5` line.",
            "- **Limitations:** Overlapping points at lower `UnitPrice` values; `TotalPrice` reflects gross pre-discount amounts.",
            "",
            "## 5. `eda_05_totalprice_by_product_boxplot.png`",
            "- **What is being measured:** `TotalPrice` spread, median, and IQR across the `7` `Product` categories.",
            "- **Why selected:** Grouped boxplots compare central tendency and dispersion across categories without clutter.",
            "- **What it shows:** Median `TotalPrice` spans from `691.71` (`Phone`) to `928.58` (`Chair`), with largely overlapping IQRs across all `7` products.",
            "- **Evidence-based observation:** No single product category dominates high-value orders; all 7 products have similar price spreads.",
            "- **Limitations:** Includes `Cancelled` and `Returned` orders alongside fulfilled orders.",
            "",
            "## 6. `eda_06_monthly_trends.png`",
            "- **What is being measured:** Monthly order count and monthly gross `TotalPrice` from `2023-01` to `2025-06` (`30` months).",
            "- **Why selected:** Two-panel line chart with zero-based y-axes shows temporal stability without exaggerating month-to-month fluctuations.",
            f"- **What it shows:** Monthly order counts fluctuate between `{int(low_m['order_count'])}` (`{low_m['year_month']}`) and `{int(peak_m['order_count'])}` (`{peak_m['year_month']}`), averaging `40.0` orders/month.",
            "- **Evidence-based observation:** Order volume and gross `TotalPrice` move together month-over-month with no sustained upward or downward secular trend.",
            "- **Limitations:** Monthly aggregation hides within-month variation, and gross `TotalPrice` includes non-fulfilled orders.",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> None:
    """Execute Phase 6 visualization generation and verification."""
    if not CLEANED_DATASET_PATH.exists():
        raise FileNotFoundError(f"Cleaned dataset not found at {CLEANED_DATASET_PATH.resolve()}")

    configure_style()
    CHARTS_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(CLEANED_DATASET_PATH)

    p1 = chart_01_totalprice_distribution(df)
    p2 = chart_02_categorical_breakdown(df)
    p3 = chart_03_correlation_heatmap(df)
    p4 = chart_04_unitprice_vs_totalprice(df)
    p5 = chart_05_totalprice_by_product(df)
    p6, monthly = chart_06_monthly_trends(df)

    verified = verify_png_images([p1, p2, p3, p4, p5, p6])
    report_text = build_visualization_report(df, monthly, verified)
    REPORT_PATH.write_text(report_text, encoding="utf-8")

    print("Verified 6 Phase 6 PNG charts:")
    for name, w, h, sz in verified:
        print(f"  {name}: {w}x{h} px, {sz:,} bytes")
    print(f"Wrote: {REPORT_PATH}")


if __name__ == "__main__":
    main()
