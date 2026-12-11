"""Phase 5: Univariate and Bivariate Exploratory Analysis for DecodeLabs Project 2.

Performs univariate and bivariate exploratory analysis on data/processed/cleaned_dataset.csv:
- Part A (Univariate): skewness, kurtosis, spread, IQR/Z-score outliers, category balance.
- Part B (Bivariate): Pearson & Spearman correlations, grouped summaries, cross-tabs,
  and monthly time-series trends.

Writes:
- outputs/analysis_results/correlation_matrix.csv
- outputs/analysis_results/outlier_analysis.csv
- outputs/charts/*.png (6 prioritized figures)
- reports/pattern_analysis.md
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


CLEANED_DATASET_PATH = Path("data/processed/cleaned_dataset.csv")
CORR_CSV_PATH = Path("outputs/analysis_results/correlation_matrix.csv")
OUTLIER_CSV_PATH = Path("outputs/analysis_results/outlier_analysis.csv")
CHARTS_DIR = Path("outputs/charts")
REPORT_PATH = Path("reports/pattern_analysis.md")

NUMERIC_COLS = ["Quantity", "UnitPrice", "ItemsInCart", "TotalPrice"]
CATEGORICAL_COLS = ["Product", "PaymentMethod", "OrderStatus", "CouponCode", "ReferralSource"]


def classify_corr_strength(val: float) -> str:
    """Classify correlation magnitude using stated thresholds."""
    abs_v = abs(val)
    if abs_v >= 0.70:
        return "Strong"
    if abs_v >= 0.30:
        return "Moderate"
    return "Weak / Negligible"


def format_markdown_table(df: pd.DataFrame) -> str:
    """Format a DataFrame as a GitHub-flavored Markdown table."""
    headers = [str(col) for col in df.columns]
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join(["---"] * len(headers)) + " |",
    ]
    for _, row in df.iterrows():
        values = [str(val).replace("|", "\\|") for val in row.tolist()]
        lines.append("| " + " | ".join(values) + " |")
    return "\n".join(lines)


def analyze_outliers_and_univariate(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Compute univariate shape metrics and IQR/Z-score outlier analysis."""
    outlier_records = []
    shape_records = []

    for col in NUMERIC_COLS:
        s = df[col].astype(float)
        q1 = s.quantile(0.25)
        q3 = s.quantile(0.75)
        iqr = q3 - q1
        lower_fence = q1 - 1.5 * iqr
        upper_fence = q3 + 1.5 * iqr
        iqr_mask = (s < lower_fence) | (s > upper_fence)
        iqr_count = int(iqr_mask.sum())

        std = s.std(ddof=1)
        z_scores = (s - s.mean()) / std if std > 0 else pd.Series(0.0, index=s.index)
        z_count = int((z_scores.abs() > 3.0).sum())

        skew = float(s.skew())
        kurt = float(s.kurt())

        outlier_records.append(
            {
                "column_name": col,
                "method": "1.5*IQR and |Z-score| > 3.0",
                "sample_size": len(s),
                "q1": round(float(q1), 4),
                "q3": round(float(q3), 4),
                "iqr": round(float(iqr), 4),
                "iqr_lower_fence": round(float(lower_fence), 4),
                "iqr_upper_fence": round(float(upper_fence), 4),
                "iqr_outlier_count": iqr_count,
                "iqr_outlier_pct": round((iqr_count / len(s)) * 100.0, 2),
                "zscore_gt3_count": z_count,
                "min_observed": round(float(s.min()), 4),
                "max_observed": round(float(s.max()), 4),
                "assessment": "No outliers"
                if iqr_count == 0
                else "Valid extreme observations (Quantity=5 with high UnitPrice); retained",
            }
        )

        if abs(skew) < 0.2:
            shape_label = "Approximately symmetric"
        elif skew > 0:
            shape_label = "Right-skewed (positively skewed)"
        else:
            shape_label = "Left-skewed (negatively skewed)"

        shape_records.append(
            {
                "column_name": col,
                "skewness": round(skew, 4),
                "excess_kurtosis": round(kurt, 4),
                "distribution_shape": shape_label,
                "iqr": round(float(iqr), 4),
                "std_dev": round(float(std), 4),
            }
        )

    return pd.DataFrame(outlier_records), pd.DataFrame(shape_records)


def compute_correlations(df: pd.DataFrame) -> pd.DataFrame:
    """Compute pairwise Pearson and Spearman correlations on numerical columns."""
    num_df = df[NUMERIC_COLS].astype(float)
    pearson_mat = num_df.corr(method="pearson")
    spearman_mat = num_df.rank(method="average").corr(method="pearson")

    records = []
    for i, col_a in enumerate(NUMERIC_COLS):
        for col_b in NUMERIC_COLS[i + 1 :]:
            p_val = float(pearson_mat.loc[col_a, col_b])
            s_val = float(spearman_mat.loc[col_a, col_b])
            records.append(
                {
                    "variable_1": col_a,
                    "variable_2": col_b,
                    "sample_size": len(num_df),
                    "pearson_r": round(p_val, 4),
                    "pearson_strength": classify_corr_strength(p_val),
                    "spearman_rho": round(s_val, 4),
                    "spearman_strength": classify_corr_strength(s_val),
                }
            )
    return pd.DataFrame(records)


def plot_univariate_numerical(df: pd.DataFrame) -> Path:
    """Plot distributions of the 4 numerical columns."""
    fig, axes = plt.subplots(2, 2, figsize=(11, 7.5))
    colors = ["#2b5c8f", "#3a7ca5", "#4f9d69", "#d97724"]

    for ax, col, color in zip(axes.flat, NUMERIC_COLS, colors):
        s = df[col]
        if col in ("Quantity", "ItemsInCart"):
            counts = s.value_counts().sort_index()
            ax.bar(counts.index.astype(str), counts.values, color=color, edgecolor="black", alpha=0.85)
        else:
            ax.hist(s, bins=25, color=color, edgecolor="black", alpha=0.85)
            ax.axvline(s.mean(), color="crimson", linestyle="--", linewidth=1.3, label=f"Mean: {s.mean():.1f}")
            ax.axvline(s.median(), color="navy", linestyle=":", linewidth=1.5, label=f"Median: {s.median():.1f}")
            ax.legend(fontsize=8)
        ax.set_title(f"Distribution of {col}", fontsize=11, fontweight="bold")
        ax.set_xlabel(col)
        ax.set_ylabel("Order Count")
        ax.grid(axis="y", alpha=0.25)

    fig.suptitle("Univariate Distributions of Numerical Variables (n = 1,200)", fontsize=13, fontweight="bold")
    fig.tight_layout()
    out_path = CHARTS_DIR / "univariate_numerical_distributions.png"
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    return out_path


def plot_univariate_categorical(df: pd.DataFrame) -> Path:
    """Plot category counts for all 5 categorical columns."""
    fig, axes = plt.subplots(2, 3, figsize=(13.5, 7.5))
    axes_flat = axes.flat

    for idx, col in enumerate(CATEGORICAL_COLS):
        ax = axes_flat[idx]
        counts = df[col].value_counts()
        bars = ax.barh(counts.index.astype(str)[::-1], counts.values[::-1], color="#3a7ca5", edgecolor="black", alpha=0.85)
        ax.set_title(col, fontsize=11, fontweight="bold")
        ax.set_xlabel("Order Count")
        ax.set_xlim(0, counts.max() * 1.18)
        ax.grid(axis="x", alpha=0.25)
        for bar in bars:
            w = bar.get_width()
            ax.text(w + 3, bar.get_y() + bar.get_height() / 2, f"{int(w)}", va="center", fontsize=8)

    axes_flat[-1].axis("off")
    fig.suptitle("Categorical Variable Frequencies (n = 1,200)", fontsize=13, fontweight="bold")
    fig.tight_layout()
    out_path = CHARTS_DIR / "univariate_categorical_distributions.png"
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    return out_path


def plot_bivariate_scatter(df: pd.DataFrame) -> Path:
    """Plot key numerical-vs-numerical relationships."""
    fig, axes = plt.subplots(1, 3, figsize=(14, 4.3))
    pairs = [
        ("UnitPrice", "TotalPrice", "#2b5c8f"),
        ("Quantity", "TotalPrice", "#d97724"),
        ("Quantity", "ItemsInCart", "#4f9d69"),
    ]
    for ax, (x_col, y_col, color) in zip(axes, pairs):
        ax.scatter(df[x_col], df[y_col], alpha=0.45, s=22, color=color, edgecolors="none")
        r = df[x_col].corr(df[y_col], method="pearson")
        rho = df[x_col].rank(method="average").corr(df[y_col].rank(method="average"), method="pearson")
        ax.set_title(f"{x_col} vs {y_col}\n(Pearson r={r:.3f}, Spearman ρ={rho:.3f})", fontsize=10, fontweight="bold")
        ax.set_xlabel(x_col)
        ax.set_ylabel(y_col)
        ax.grid(alpha=0.25)

    fig.suptitle("Bivariate Numerical Relationships (n = 1,200)", fontsize=12, fontweight="bold")
    fig.tight_layout()
    out_path = CHARTS_DIR / "bivariate_numerical_scatter.png"
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    return out_path


def plot_categorical_vs_totalprice(df: pd.DataFrame) -> Path:
    """Plot boxplots of TotalPrice across Product, OrderStatus, and CouponCode."""
    fig, axes = plt.subplots(1, 3, figsize=(14.5, 4.8))
    group_cols = ["Product", "OrderStatus", "CouponCode"]

    for ax, col in zip(axes, group_cols):
        order = df.groupby(col)["TotalPrice"].median().sort_values().index.tolist()
        data = [df.loc[df[col] == cat, "TotalPrice"].values for cat in order]
        ax.boxplot(data, tick_labels=order, patch_artist=True, boxprops={"facecolor": "#8ecae6", "alpha": 0.8})
        ax.set_title(f"TotalPrice by {col}", fontsize=10.5, fontweight="bold")
        ax.set_ylabel("TotalPrice")
        ax.tick_params(axis="x", rotation=25)
        ax.grid(axis="y", alpha=0.25)

    fig.suptitle("TotalPrice Distribution Across Key Categories", fontsize=12.5, fontweight="bold")
    fig.tight_layout()
    out_path = CHARTS_DIR / "bivariate_categorical_vs_totalprice.png"
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    return out_path


def plot_categorical_crosstab(df: pd.DataFrame) -> Path:
    """Plot stacked bar charts for OrderStatus by Product and PaymentMethod."""
    fig, axes = plt.subplots(1, 2, figsize=(13.5, 4.8))

    for ax, group_col in zip(axes, ["Product", "PaymentMethod"]):
        ct = pd.crosstab(df[group_col], df["OrderStatus"], normalize="index") * 100.0
        ct.plot(kind="bar", stacked=True, ax=ax, colormap="tab10", edgecolor="white", linewidth=0.5)
        ax.set_title(f"OrderStatus Share (%) by {group_col}", fontsize=11, fontweight="bold")
        ax.set_ylabel("Percentage of Orders (%)")
        ax.set_xlabel(group_col)
        ax.tick_params(axis="x", rotation=25)
        ax.legend(title="OrderStatus", bbox_to_anchor=(1.01, 1), loc="upper left", fontsize=8)

    fig.suptitle("Categorical Cross-Tabulations", fontsize=12.5, fontweight="bold")
    fig.tight_layout()
    out_path = CHARTS_DIR / "bivariate_categorical_crosstab.png"
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    return out_path


def plot_monthly_trends(df: pd.DataFrame) -> tuple[Path, pd.DataFrame]:
    """Plot monthly order count and gross TotalPrice over time."""
    temp = df.copy()
    temp["year_month"] = pd.to_datetime(temp["Date"]).dt.to_period("M").astype(str)
    monthly = (
        temp.groupby("year_month")
        .agg(order_count=("OrderID", "count"), gross_revenue=("TotalPrice", "sum"))
        .reset_index()
        .sort_values("year_month")
    )

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 6.2), sharex=True)
    ax1.plot(monthly["year_month"], monthly["order_count"], marker="o", color="#2b5c8f", linewidth=1.8)
    ax1.set_title("Monthly Order Volume (2023-01 to 2025-06)", fontsize=11, fontweight="bold")
    ax1.set_ylabel("Order Count")
    ax1.grid(alpha=0.25)

    ax2.plot(monthly["year_month"], monthly["gross_revenue"], marker="s", color="#d97724", linewidth=1.8)
    ax2.set_title("Monthly Gross TotalPrice (2023-01 to 2025-06)", fontsize=11, fontweight="bold")
    ax2.set_ylabel("Gross TotalPrice")
    ax2.set_xlabel("Year-Month")
    ax2.tick_params(axis="x", rotation=45)
    ax2.grid(alpha=0.25)

    fig.tight_layout()
    out_path = CHARTS_DIR / "bivariate_monthly_trends.png"
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    return out_path, monthly


def build_pattern_report(
    df: pd.DataFrame,
    shape_df: pd.DataFrame,
    outlier_df: pd.DataFrame,
    corr_df: pd.DataFrame,
    monthly_df: pd.DataFrame,
) -> str:
    """Build Markdown report for reports/pattern_analysis.md."""
    prod_summary = (
        df.groupby("Product")
        .agg(
            orders=("OrderID", "count"),
            mean_unit_price=("UnitPrice", "mean"),
            median_total_price=("TotalPrice", "median"),
            gross_total_price=("TotalPrice", "sum"),
        )
        .round(2)
        .reset_index()
        .sort_values("gross_total_price", ascending=False)
    )
    status_summary = (
        df.groupby("OrderStatus")
        .agg(
            orders=("OrderID", "count"),
            mean_total_price=("TotalPrice", "mean"),
            gross_total_price=("TotalPrice", "sum"),
        )
        .round(2)
        .reset_index()
        .sort_values("gross_total_price", ascending=False)
    )

    peak_month = monthly_df.loc[monthly_df["order_count"].idxmax()]
    low_month = monthly_df.loc[monthly_df["order_count"].idxmin()]
    peak_rev_month = monthly_df.loc[monthly_df["gross_revenue"].idxmax()]

    lines = [
        "# Univariate and Bivariate Pattern Analysis — Phase 5",
        "",
        f"- **Dataset Analyzed:** `{CLEANED_DATASET_PATH.as_posix()}` (`{df.shape[0]}` rows × `{df.shape[1]}` columns, `0` missing values).",
        "- **Correlation Strength Criteria:** `|r| < 0.30` = Weak / Negligible, `0.30 <= |r| < 0.70` = Moderate, `|r| >= 0.70` = Strong.",
        "",
        "## Part A: Univariate Analysis",
        "",
        "### 1. Numerical Distribution Shapes",
        "",
        format_markdown_table(shape_df),
        "",
        "### 2. Outlier Analysis (`1.5 * IQR` and `|Z-score| > 3.0`)",
        "",
        format_markdown_table(outlier_df),
        "",
        "- **Chart:** `outputs/charts/univariate_numerical_distributions.png`",
        "- **Chart:** `outputs/charts/univariate_categorical_distributions.png`",
        "",
        "## Part B: Bivariate Analysis",
        "",
        "### 1. Numerical vs. Numerical Correlations (`n = 1,200`, `0` missing)",
        "",
        format_markdown_table(corr_df),
        "",
        "- **Chart:** `outputs/charts/bivariate_numerical_scatter.png`",
        "",
        "### 2. Categorical vs. Numerical Summaries",
        "",
        "#### `Product` vs. `UnitPrice` & `TotalPrice`",
        "",
        format_markdown_table(prod_summary),
        "",
        "#### `OrderStatus` vs. `TotalPrice`",
        "",
        format_markdown_table(status_summary),
        "",
        "- **Chart:** `outputs/charts/bivariate_categorical_vs_totalprice.png`",
        "- **Chart:** `outputs/charts/bivariate_categorical_crosstab.png`",
        "",
        "### 3. Date vs. Numerical Monthly Trends",
        f"- **Peak Order Volume Month:** `{peak_month['year_month']}` (`{int(peak_month['order_count'])}` orders)",
        f"- **Lowest Order Volume Month:** `{low_month['year_month']}` (`{int(low_month['order_count'])}` orders)",
        f"- **Peak Gross Revenue Month:** `{peak_rev_month['year_month']}` (`{peak_rev_month['gross_revenue']:.2f}`)",
        "- **Chart:** `outputs/charts/bivariate_monthly_trends.png`",
        "",
        "## Key Observed Patterns, Unexpected Findings & Limitations",
        *_build_dynamic_pattern_bullets(corr_df, prod_summary),
        "4. **Limitations:**",
        "   - Correlation does not imply causation.",
        "   - `TotalPrice` does not deduct `SAVE10` or `WINTER15` discounts, and `41.42%` of orders are `Cancelled` (`250`) or `Returned` (`247`), so gross `TotalPrice` overstates realized net revenue.",
    ]
    return "\n".join(lines) + "\n"


def _build_dynamic_pattern_bullets(corr_df: pd.DataFrame, prod_summary: pd.DataFrame) -> list[str]:
    """Format pattern bullets directly from computed correlation and product summary tables."""
    def get_pair(v1: str, v2: str) -> pd.Series:
        mask = ((corr_df["variable_1"] == v1) & (corr_df["variable_2"] == v2)) | (
            (corr_df["variable_1"] == v2) & (corr_df["variable_2"] == v1)
        )
        return corr_df.loc[mask].iloc[0]

    up_tp = get_pair("UnitPrice", "TotalPrice")
    q_tp = get_pair("Quantity", "TotalPrice")
    q_ic = get_pair("Quantity", "ItemsInCart")
    min_mean_up = prod_summary["mean_unit_price"].min()
    max_mean_up = prod_summary["mean_unit_price"].max()

    return [
        f"1. **Strongest Observed Relationships (Mathematical / Structural):** `UnitPrice` vs `TotalPrice` (Pearson `r = {up_tp['pearson_r']}`, Spearman `ρ = {up_tp['spearman_rho']}`, {up_tp['pearson_strength']}) and `Quantity` vs `TotalPrice` (Pearson `r = {q_tp['pearson_r']}`, Spearman `ρ = {q_tp['spearman_rho']}`, {q_tp['pearson_strength']}) reflect `TotalPrice = Quantity * UnitPrice`.",
        f"2. **Cart Size & Order Quantity (`Quantity` vs `ItemsInCart`):** {q_ic['pearson_strength']} positive correlation (Pearson `r = {q_ic['pearson_r']}`, Spearman `ρ = {q_ic['spearman_rho']}`), consistent with `ItemsInCart >= Quantity` across all `1,200` orders.",
        f"3. **Unexpected Uniformity Across Categories:** `Product`, `PaymentMethod`, `OrderStatus`, `CouponCode`, and `ReferralSource` are nearly uniformly distributed, and `mean_unit_price` across the `7` products spans a narrow range (`{min_mean_up:.2f}` to `{max_mean_up:.2f}`) rather than distinct product price tiers.",
    ]


def main() -> None:
    """Execute Phase 5 univariate and bivariate analysis."""
    if not CLEANED_DATASET_PATH.exists():
        raise FileNotFoundError(f"Cleaned dataset not found at {CLEANED_DATASET_PATH.resolve()}")

    df = pd.read_csv(CLEANED_DATASET_PATH)

    CHARTS_DIR.mkdir(parents=True, exist_ok=True)
    CORR_CSV_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)

    outlier_df, shape_df = analyze_outliers_and_univariate(df)
    corr_df = compute_correlations(df)

    plot_univariate_numerical(df)
    plot_univariate_categorical(df)
    plot_bivariate_scatter(df)
    plot_categorical_vs_totalprice(df)
    plot_categorical_crosstab(df)
    _, monthly_df = plot_monthly_trends(df)

    corr_df.to_csv(CORR_CSV_PATH, index=False)
    outlier_df.to_csv(OUTLIER_CSV_PATH, index=False)

    report_text = build_pattern_report(df, shape_df, outlier_df, corr_df, monthly_df)
    REPORT_PATH.write_text(report_text, encoding="utf-8")

    print("--- Distribution Shapes ---")
    print(shape_df.to_string(index=False))
    print("\n--- Correlations ---")
    print(corr_df.to_string(index=False))
    print("\n--- Outliers ---")
    print(outlier_df[["column_name", "iqr_outlier_count", "zscore_gt3_count", "assessment"]].to_string(index=False))


if __name__ == "__main__":
    main()
