"""Phase 5: Build the Executive PPTX Presentation and Final DOCX Report.

Uses only validated Phase 3 PNG charts and verified Phase 0-4 calculations.
No new charts are generated and no values are altered.
"""

from pathlib import Path
from PIL import Image
from docx import Document
from docx.shared import Inches as DocxInches, Pt as DocxPt, RGBColor as DocxRGB
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CHARTS_DIR = PROJECT_ROOT / "outputs" / "charts"
PPTX_PATH = PROJECT_ROOT / "outputs" / "Project4_Executive_Presentation.pptx"
DOCX_PATH = PROJECT_ROOT / "outputs" / "Project4_Final_Report.docx"

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)

COLOR_DARK = RGBColor(0x1E, 0x29, 0x3B)
COLOR_MUTED = RGBColor(0x47, 0x55, 0x69)
COLOR_BLUE = RGBColor(0x1D, 0x4E, 0xD8)
COLOR_RED = RGBColor(0xB9, 0x1C, 0x1C)
COLOR_BG_LIGHT = RGBColor(0xF8, 0xFA, 0xFC)
COLOR_BORDER = RGBColor(0xCB, 0xD5, 0xE1)

FONT_NAME = "Segoe UI"


def add_header(slide, action_title: str, subtitle: str) -> None:
    """Add consistent action title and subtitle at top-left."""
    tb = slide.shapes.add_textbox(Inches(0.6), Inches(0.32), Inches(12.1), Inches(1.05))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0

    p1 = tf.paragraphs[0]
    p1.text = action_title
    p1.font.name = FONT_NAME
    p1.font.size = Pt(21)
    p1.font.bold = True
    p1.font.color.rgb = COLOR_DARK

    p2 = tf.add_paragraph()
    p2.text = subtitle
    p2.font.name = FONT_NAME
    p2.font.size = Pt(12)
    p2.font.color.rgb = COLOR_MUTED
    p2.space_before = Pt(4)


def add_footer(slide, text: str, slide_num: int) -> None:
    """Add consistent footnote and slide number."""
    tb = slide.shapes.add_textbox(Inches(0.6), Inches(7.05), Inches(11.2), Inches(0.32))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = 0
    p = tf.paragraphs[0]
    p.text = text
    p.font.name = FONT_NAME
    p.font.size = Pt(9.5)
    p.font.color.rgb = COLOR_MUTED

    num_tb = slide.shapes.add_textbox(Inches(12.0), Inches(7.05), Inches(0.75), Inches(0.32))
    ntf = num_tb.text_frame
    np = ntf.paragraphs[0]
    np.text = f"{slide_num}"
    np.alignment = PP_ALIGN.RIGHT
    np.font.name = FONT_NAME
    np.font.size = Pt(9.5)
    np.font.color.rgb = COLOR_MUTED


def add_kpi_card(
    slide,
    left: float,
    top: float,
    width: float,
    height: float,
    value: str,
    label: str,
    accent: RGBColor = COLOR_BLUE,
) -> None:
    """Add a clean, border-subtle KPI callout box."""
    shape = slide.shapes.add_shape(
        1, Inches(left), Inches(top), Inches(width), Inches(height)  # Rectangle
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = COLOR_BG_LIGHT
    shape.line.color.rgb = COLOR_BORDER
    shape.line.width = Pt(1)

    tf = shape.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.18)
    tf.margin_right = Inches(0.14)

    p1 = tf.paragraphs[0]
    p1.text = value
    p1.font.name = FONT_NAME
    p1.font.size = Pt(22)
    p1.font.bold = True
    p1.font.color.rgb = accent

    p2 = tf.add_paragraph()
    p2.text = label
    p2.font.name = FONT_NAME
    p2.font.size = Pt(11)
    p2.font.color.rgb = COLOR_MUTED
    p2.space_before = Pt(3)


def add_bullets(
    slide,
    left: float,
    top: float,
    width: float,
    height: float,
    items: list[tuple[str, str]],
    font_size: int = 13,
) -> None:
    """Add clean bullet points with bold lead-ins."""
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = 0

    for idx, (lead, body) in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(10)
        r1 = p.add_run()
        r1.text = f"• {lead}: " if lead else "• "
        r1.font.name = FONT_NAME
        r1.font.size = Pt(font_size)
        r1.font.bold = True
        r1.font.color.rgb = COLOR_DARK

        r2 = p.add_run()
        r2.text = body
        r2.font.name = FONT_NAME
        r2.font.size = Pt(font_size)
        r2.font.color.rgb = COLOR_MUTED


def add_picture_fit(
    slide, img_path: Path, left: float, top: float, max_w: float, max_h: float
) -> None:
    """Insert an image preserving aspect ratio inside (max_w, max_h)."""
    with Image.open(img_path) as im:
        iw, ih = im.size
    aspect = iw / ih
    w = max_w
    h = w / aspect
    if h > max_h:
        h = max_h
        w = h * aspect
    slide.shapes.add_picture(str(img_path), Inches(left), Inches(top), width=Inches(w), height=Inches(h))


def build_pptx() -> None:
    """Create the 10-slide executive PPTX presentation."""
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    blank_layout = prs.slide_layouts[6]

    std_footer = (
        "Source: Dataset for Data Analytics.xlsx (prepared n = 1,200 orders, "
        "2023-01-01 to 2025-06-30). TotalPrice = Quantity × UnitPrice (gross, not recognized revenue)."
    )

    # Slide 1: Title
    s1 = prs.slides.add_slide(blank_layout)
    tb = s1.shapes.add_textbox(Inches(0.9), Inches(2.1), Inches(11.5), Inches(2.8))
    tf = tb.text_frame
    tf.word_wrap = True
    p1 = tf.paragraphs[0]
    p1.text = "Order Performance & Fulfillment Audit"
    p1.font.name = FONT_NAME
    p1.font.size = Pt(36)
    p1.font.bold = True
    p1.font.color.rgb = COLOR_DARK

    p2 = tf.add_paragraph()
    p2.text = (
        "An evidence-based data visualization and Situation–Complication–Resolution (SCR) "
        "analysis of 1,200 recorded orders (January 2023 – June 2025)"
    )
    p2.font.name = FONT_NAME
    p2.font.size = Pt(17)
    p2.font.color.rgb = COLOR_BLUE
    p2.space_before = Pt(14)

    p3 = tf.add_paragraph()
    p3.text = "Project 4 – Data Analytics & Business Storytelling"
    p3.font.name = FONT_NAME
    p3.font.size = Pt(13)
    p3.font.color.rgb = COLOR_MUTED
    p3.space_before = Pt(22)

    # Slide 2: Situation
    s2 = prs.slides.add_slide(blank_layout)
    add_header(
        s2,
        "Baseline: 1,200 Orders Totaling 1,264,762 in Recorded Gross Value (Jan 2023 – Jun 2025)",
        "Situation — Dataset scope, time coverage, and explicit metric definitions",
    )
    add_kpi_card(s2, 0.6, 1.55, 2.85, 1.25, "1,200", "Unique Orders (1,189 customers)")
    add_kpi_card(s2, 3.68, 1.55, 2.85, 1.25, "3,535", "Total Units Ordered (Quantity)")
    add_kpi_card(s2, 6.76, 1.55, 2.95, 1.25, "1,264,762", "Recorded Gross Value (TotalPrice)")
    add_kpi_card(s2, 9.94, 1.55, 2.8, 1.25, "1,053.97", "Mean Recorded Order Value")

    add_bullets(
        s2,
        0.6,
        3.15,
        12.1,
        3.5,
        [
            ("Time Window", "30 consecutive months (2023-01-01 to 2025-06-30; 10 quarters). 2025 covers H1 (Q1–Q2) only."),
            ("Metric Definition", "TotalPrice equals Quantity × UnitPrice on 100% of rows (pre-discount gross order value, not recognized revenue)."),
            ("Data Quality", "0 duplicate OrderIDs, 0 non-positive values; 309 missing CouponCode rows reflect orders without a coupon."),
            ("Privacy & Scope", "CustomerID, ShippingAddress, and TrackingNumber were excluded from all visualizations."),
        ],
        font_size=14,
    )
    add_footer(s2, std_footer, 2)

    # Slide 3: Analytical Approach
    s3 = prs.slides.add_slide(blank_layout)
    add_header(
        s3,
        "Five Focused Charts Answer Core Business Questions Without Distorting the Data",
        "Analytical Approach — Chart selection matched to question type and data constraints",
    )
    rows = [
        ("Topic / Question", "Selected Chart", "Analytical Rationale"),
        ("Q1: Order status distribution", "Ranked horizontal bar", "Separates Cancelled/Returned from Delivered/Shipped/Pending; avoids pie clutter."),
        ("Q2: Quarterly order trend", "Zero-based line chart", "Shows 10-quarter trajectory (2023Q1–2025Q2) without partial-year 2025 distortion."),
        ("Q3: Product & status mix", "Stacked horizontal bar", "Compares 7 products on gross value while exposing status mix via color + pattern."),
        ("Q4: Referral source share", "Ranked horizontal bar", "Compares 5 unordered acquisition channels cleanly with direct labels."),
        ("Q5: Payment method AOV", "Ranked horizontal bar", "Contrasts average recorded order value and order counts across 5 payment methods."),
        ("Rejected: Quantity vs. TotalPrice", "Excluded", "TotalPrice = Quantity × UnitPrice across 5 integer quantities (tautological stripes)."),
    ]
    tbl_shape = s3.shapes.add_table(len(rows), 3, Inches(0.6), Inches(1.55), Inches(12.1), Inches(4.9))
    tbl = tbl_shape.table
    tbl.columns[0].width = Inches(3.2)
    tbl.columns[1].width = Inches(2.5)
    tbl.columns[2].width = Inches(6.4)
    for r_idx, row in enumerate(rows):
        for c_idx, val in enumerate(row):
            cell = tbl.cell(r_idx, c_idx)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.fill.solid()
            cell.fill.fore_color.rgb = COLOR_DARK if r_idx == 0 else (COLOR_BG_LIGHT if r_idx % 2 == 1 else RGBColor(0xFF, 0xFF, 0xFF))
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.name = FONT_NAME
            p.font.size = Pt(11.5 if r_idx == 0 else 11)
            p.font.bold = r_idx == 0 or c_idx == 0
            p.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF) if r_idx == 0 else COLOR_DARK
    add_footer(s3, std_footer, 3)

    # Slide 4: Key Finding 1 / Complication
    s4 = prs.slides.add_slide(blank_layout)
    add_header(
        s4,
        "Complication: Cancelled & Returned Orders Represent 41.4% (497 of 1,200) of Orders",
        "Key Finding 1 — Nearly half of recorded gross order value (519,674) is non-fulfilled",
    )
    add_kpi_card(s4, 0.6, 1.5, 3.1, 1.25, "41.4% (497)", "Cancelled (250) + Returned (247)", accent=COLOR_RED)
    add_bullets(
        s4,
        0.6,
        3.0,
        3.1,
        3.6,
        [
            ("Delivered", "231 orders (19.2%), 242,600 gross value."),
            ("Shipped", "235 orders (19.6%), 246,160 gross value."),
            ("Pending", "237 orders (19.8%), 256,328 gross value."),
            ("Implication", "Gross TotalPrice cannot be treated as realized revenue without refund rules."),
        ],
        font_size=12,
    )
    add_picture_fit(s4, CHARTS_DIR / "order_status_breakdown.png", 3.9, 1.45, 8.9, 5.3)
    add_footer(s4, std_footer, 4)

    # Slide 5: Key Finding 2 (Quarterly Trend)
    s5 = prs.slides.add_slide(blank_layout)
    add_header(
        s5,
        "Comparable H1 Gross Order Value Declined 19.1% From 2023 H1 to 2025 H1",
        "Key Finding 2 — Quarterly value peaked in 2024Q2 (145,591) and troughed in 2025Q1 (103,618)",
    )
    add_kpi_card(s5, 0.6, 1.5, 3.1, 1.25, "-19.1% H1", "286.5k (23 H1) → 231.9k (25 H1)", accent=COLOR_BLUE)
    add_bullets(
        s5,
        0.6,
        3.0,
        3.1,
        3.6,
        [
            ("2023 H1", "286,502 across 252 orders."),
            ("2024 H1", "257,059 across 237 orders."),
            ("2025 H1", "231,883 across 231 orders."),
            ("Caveat", "2025 covers Q1–Q2 only; 2025Q2 rebounded to 128,265 (n=118)."),
        ],
        font_size=12,
    )
    add_picture_fit(s5, CHARTS_DIR / "quarterly_order_trend.png", 3.9, 1.45, 8.9, 5.3)
    add_footer(s5, std_footer, 5)

    # Slide 6: Key Finding 3 (Product Mix)
    s6 = prs.slides.add_slide(blank_layout)
    add_header(
        s6,
        "Chair (195,620) and Printer (195,613) Lead Gross Value; Every SKU Shows High Returns",
        "Key Finding 3 — Product gross value spans 151,722 (Phone) to 195,620 (Chair)",
    )
    add_picture_fit(s6, CHARTS_DIR / "product_performance_status_mix.png", 0.6, 1.42, 9.2, 5.4)
    add_bullets(
        s6,
        10.0,
        1.65,
        2.85,
        4.8,
        [
            ("Top Volume", "Chair (562 units) and Printer (181 orders) lead gross value."),
            ("Trailing SKU", "Phone records 151,722 (156 orders, 411 units), 22.4% below Chair."),
            ("Shared Risk", "Cancelled and Returned segments are substantial across all 7 products."),
        ],
        font_size=12,
    )
    add_footer(s6, std_footer, 6)

    # Slide 7: Additional Findings (Referral & Payment)
    s7 = prs.slides.add_slide(blank_layout)
    add_header(
        s7,
        "Instagram Leads Referral Value (21.8%); Credit Card Leads Average Order Value (1,128)",
        "Additional Findings — Descriptive channel and payment patterns (non-causal)",
    )
    add_picture_fit(s7, CHARTS_DIR / "referral_source_performance.png", 0.55, 1.55, 6.0, 3.85)
    add_picture_fit(s7, CHARTS_DIR / "payment_method_aov.png", 6.78, 1.55, 6.0, 3.85)
    add_bullets(
        s7,
        0.6,
        5.55,
        12.1,
        1.3,
        [
            ("Referral Channels", "Instagram (275,285; 21.8%) and Email (261,809; 20.7%) lead; spread to Referral (17.9%) is modest."),
            ("Payment Methods", "Credit Card AOV (1,127.55) is 12.6% above Debit Card (1,001.56); Online leads order count (n=258)."),
        ],
        font_size=12,
    )
    add_footer(s7, std_footer, 7)

    # Slide 8: Resolution
    s8 = prs.slides.add_slide(blank_layout)
    add_header(
        s8,
        "Resolution: Audit Cancellations, Define Revenue Rules, and Collect Missing Cost Data",
        "Evidence-grounded next steps separating proof, suggestion, and open data gaps",
    )
    cols = [
        ("What the Data Proves", COLOR_BLUE, [
            ("Gross Metric", "TotalPrice = Quantity × UnitPrice on all 1,200 rows (pre-discount)."),
            ("High Non-Fulfillment", "41.4% of orders (497/1,200) are Cancelled or Returned."),
            ("H1 Softening", "H1 gross order value fell 19.1% from 2023 H1 to 2025 H1."),
        ]),
        ("What the Data Suggests", COLOR_DARK, [
            ("Operational Priority", "Fulfillment/return friction outweighs single-SKU or single-channel risk."),
            ("Balanced Mix", "No single product (>15.5%) or channel (>21.8%) dominates demand."),
            ("Pending Backlog", "19.8% of orders (237) remain Pending and need resolution."),
        ]),
        ("Data Needed to Confirm", COLOR_RED, [
            ("Accounting Rules", "Settlement/refund treatment for Pending, Shipped, and Returned orders."),
            ("Root Causes", "Structured cancellation and return reason codes."),
            ("Unit Economics", "Product COGS/margins, channel CAC, and actual coupon discounts."),
        ]),
    ]
    for idx, (heading, accent, bullets) in enumerate(cols):
        x = 0.6 + idx * 4.15
        box = s8.shapes.add_shape(1, Inches(x), Inches(1.55), Inches(3.85), Inches(5.1))
        box.fill.solid()
        box.fill.fore_color.rgb = COLOR_BG_LIGHT
        box.line.color.rgb = COLOR_BORDER
        tb = s8.shapes.add_textbox(Inches(x + 0.18), Inches(1.7), Inches(3.5), Inches(0.45))
        p = tb.text_frame.paragraphs[0]
        p.text = heading
        p.font.name = FONT_NAME
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = accent
        add_bullets(s8, x + 0.18, 2.25, 3.5, 4.2, bullets, font_size=12)
    add_footer(s8, std_footer, 8)

    # Slide 9: Limitations
    s9 = prs.slides.add_slide(blank_layout)
    add_header(
        s9,
        "Dataset Limitations Prevent Revenue, Margin, and Causal Conclusions",
        "Limitations — Guardrails for accurate executive decision-making",
    )
    add_bullets(
        s9,
        0.6,
        1.65,
        12.1,
        4.9,
        [
            ("Not Recognized Revenue", "TotalPrice is gross item value before coupon discounts and unadjusted for cancellations/returns."),
            ("No Cost or Profit Data", "COGS, shipping fees, payment processing fees, and marketing spend (CAC) are absent."),
            ("Descriptive Only (No Causation)", "Observed differences across products, channels, or payment methods cannot prove cause and effect."),
            ("Partial-Year 2025", "Only Jan–Jun 2025 (231 orders) is included; full-year 2025 comparisons are not possible."),
            ("Low Repeat Density", "Only 11 of 1,189 customers placed 2 orders, preventing customer lifetime value or cohort analysis."),
        ],
        font_size=15,
    )
    add_footer(s9, std_footer, 9)

    # Slide 10: Conclusion
    s10 = prs.slides.add_slide(blank_layout)
    add_header(
        s10,
        "Conclusion: Focus on Fulfillment Leakage and H1 Demand Before Budget Shifts",
        "Executive takeaway from 1,200 verified order records (Jan 2023 – Jun 2025)",
    )
    add_kpi_card(s10, 0.6, 1.6, 3.8, 1.35, "41.4%", "Cancelled or Returned Orders", accent=COLOR_RED)
    add_kpi_card(s10, 4.75, 1.6, 3.8, 1.35, "-19.1%", "H1 Gross Value (2023 vs. 2025)", accent=COLOR_BLUE)
    add_kpi_card(s10, 8.9, 1.6, 3.8, 1.35, "0", "Confirmed Net Revenue Rows (Rules Needed)", accent=COLOR_DARK)
    add_bullets(
        s10,
        0.6,
        3.35,
        12.1,
        3.2,
        [
            ("1. Establish Financial Clarity", "Link OrderID to settlement/refund tables so TotalPrice can be converted into verified net revenue."),
            ("2. Diagnose 41.4% Non-Fulfillment", "Capture cancellation and return reason codes before scaling marketing or inventory."),
            ("3. Investigate H1 Softening", "Compare 2023 H1 vs. 2025 H1 pricing, stockouts, and ad spend to explain the 19.1% H1 decline."),
        ],
        font_size=15,
    )
    add_footer(s10, std_footer, 10)

    PPTX_PATH.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(PPTX_PATH))


def build_docx() -> None:
    """Create the concise final DOCX report covering all 10 required sections."""
    doc = Document()

    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = DocxPt(10.5)

    title = doc.add_heading("Project 4: Order Data Analysis & Executive Report", level=0)
    title.runs[0].font.color.rgb = DocxRGB(0x1E, 0x29, 0x3B)

    meta = doc.add_paragraph(
        "Dataset: Dataset for Data Analytics.xlsx (n = 1,200 orders, 2023-01-01 to 2025-06-30) | "
        "Metric Scope: TotalPrice = Quantity × UnitPrice (recorded gross order value, not recognized revenue)"
    )
    meta.runs[0].italic = True

    sections = [
        ("1. Project Objective", [
            "Deliver an accurate, reproducible, business-focused visual analysis of the supplied order dataset using the Situation–Complication–Resolution (SCR) framework, honest zero-based charts, direct labels, and action titles without inventing data or causal claims."
        ]),
        ("2. Dataset Description", [
            "The source workbook (Dataset for Data Analytics.xlsx, Sheet1) contains 1,200 rows and 14 columns spanning January 1, 2023 to June 30, 2025 (30 consecutive months; 10 quarters). Across 1,200 unique orders (1,189 unique customers), total units ordered (Quantity) equal 3,535 and total recorded gross order value (TotalPrice) equals 1,264,761.96 (mean 1,053.97, median 823.62)."
        ]),
        ("3. Data Quality and Preparation", [
            "Integrity checks confirmed 0 duplicate rows, 0 duplicate OrderIDs, 0 non-positive numeric values, and exact mathematical consistency (TotalPrice = Quantity × UnitPrice on all 1,200 rows, max diff 4.55e-13).",
            "Missing CouponCode values (309 rows, 25.75%) occur evenly across years and represent orders without a coupon rather than data corruption. Sensitive fields (CustomerID, ShippingAddress, TrackingNumber) were excluded from data/orders_prepared.csv and all visual outputs. Non-destructive calendar columns (OrderYear, OrderMonth, OrderYearMonth, OrderQuarter, HasCoupon, AdditionalCartItems) were added without altering raw values."
        ]),
        ("4. Business Questions", [
            "Q1: How are the 1,200 orders and recorded gross order value distributed across OrderStatus categories?",
            "Q2: How have order volume and recorded gross order value trended across 2023Q1–2025Q2 (and comparable H1 periods)?",
            "Q3: Which products lead recorded gross order value, and how does OrderStatus mix compare across products?",
            "Q4: How do referral sources compare in driving order volume and recorded gross order value?",
            "Q5: How do payment methods compare in order count and average recorded order value (AOV)?"
        ]),
        ("5. Visualization Choices and Reasons", [
            "Ranked horizontal bar charts with zero-based axes and direct labels were selected for OrderStatus, ReferralSource, and PaymentMethod AOV to avoid pie-chart distortion. A zero-based line chart was selected for quarterly trends (explicitly noting 2025 covers Q1–Q2 only). A stacked horizontal bar chart with colorblind-safe Okabe-Ito colors plus hatch patterns was selected for Product × OrderStatus mix. A Quantity vs. TotalPrice scatter plot was rejected because TotalPrice = Quantity × UnitPrice across 5 integer quantities produces a mathematical tautology."
        ]),
    ]

    for heading, paras in sections:
        doc.add_heading(heading, level=1)
        for text in paras:
            doc.add_paragraph(text)

    doc.add_heading("6. Verified Insights & Validated Charts", level=1)
    chart_entries = [
        ("order_status_breakdown.png", "Cancelled (250; 20.8%; 276,396.21) and Returned (247; 20.6%; 243,277.70) account for 41.4% of orders (497/1,200). Pending (237), Shipped (235), and Delivered (231) represent the remaining 58.6%."),
        ("quarterly_order_trend.png", "Quarterly gross order value peaked in 2024Q2 (145,590.79; n=137) and troughed in 2025Q1 (103,617.61; n=113). Comparable H1 totals fell 19.1% from 2023 H1 (286,501.52) to 2024 H1 (257,059.34) to 2025 H1 (231,882.85)."),
        ("product_performance_status_mix.png", "Chair (195,620.11; 178 orders; 562 units) and Printer (195,612.61; 181 orders; 542 units) lead; Phone trails (151,722.39; 156 orders; 411 units). All 7 products carry substantial Cancelled and Returned segments."),
        ("referral_source_performance.png", "Instagram leads recorded gross order value (275,285.45; 21.8%; n=259), followed by Email (261,808.55; 20.7%; n=250), Google (250,441.48; 19.8%; n=241), Facebook (250,410.90; 19.8%; n=228), and Referral (226,815.58; 17.9%; n=222)."),
        ("payment_method_aov.png", "Credit Card records the highest AOV (1,127.55; n=234; total 263,847.63) vs. Debit Card (1,001.56; n=232; total 232,361.18), while Online leads in order count (n=258; AOV 1,017.22)."),
    ]
    for fname, caption in chart_entries:
        p = doc.add_paragraph(caption)
        p.paragraph_format.space_before = DocxPt(6)
        doc.add_picture(str(CHARTS_DIR / fname), width=DocxInches(6.2))

    remaining = [
        ("7. SCR Narrative", [
            "Situation: 1,200 recorded orders totaling 1,264,761.96 gross value across 30 months (Jan 2023–Jun 2025), evenly distributed across 7 products, 5 channels, and 5 payment methods.",
            "Complication: 41.4% of orders (497/1,200) are Cancelled or Returned, and comparable H1 gross order value declined 19.1% from 2023 H1 to 2025 H1.",
            "Resolution: Prioritize fulfillment/cancellation root-cause audits and revenue-recognition mapping before reallocating marketing spend or forecasting net revenue."
        ]),
        ("8. Recommendations", [
            "1. Join OrderID to financial settlement/refund tables to define net recognized revenue.",
            "2. Implement structured cancellation and return reason codes to diagnose the 41.4% non-fulfillment rate.",
            "3. Investigate the 19.1% H1 demand decline using pricing, inventory, and ad-spend records.",
            "4. Add product COGS, channel CAC, and actual coupon discount tables before budget reallocation."
        ]),
        ("9. Limitations", [
            "TotalPrice is gross (pre-discount) and not recognized revenue; no cost, margin, or CAC data is available; descriptive patterns do not establish causation; 2025 covers H1 only; and only 11 of 1,189 customers placed 2 orders."
        ]),
        ("10. Conclusion", [
            "The dataset reveals a balanced product and channel mix overshadowed by high non-fulfillment (41.4% Cancelled/Returned) and softening H1 gross demand (-19.1% from 2023 H1 to 2025 H1). Addressing operational fulfillment and financial data gaps is the highest-value next step."
        ]),
    ]
    for heading, paras in remaining:
        doc.add_heading(heading, level=1)
        for text in paras:
            doc.add_paragraph(text)

    DOCX_PATH.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(DOCX_PATH))


def main() -> None:
    """Generate both deliverables and run basic verification."""
    build_pptx()
    build_docx()
    print(f"PPTX created: {PPTX_PATH} ({PPTX_PATH.stat().st_size / 1024:.1f} KB)")
    print(f"DOCX created: {DOCX_PATH} ({DOCX_PATH.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
