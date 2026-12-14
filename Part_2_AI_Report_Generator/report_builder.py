from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from datetime import datetime
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
REPORT_DIR = BASE_DIR / "sample_reports"


def format_value(key, value):
    """Format KPI values for the Word report."""

    currency_keys = {
        "Total Loan Amount",
        "Average Loan Amount",
        "Total Amount Due",
        "Total Amount Paid",
        "Outstanding Amount"
    }

    if key in currency_keys:
        return f"INR {value:,.2f}"

    if "(%)" in key:
        return f"{value:.2f}%"

    if isinstance(value, (int, float)):
        return f"{value:,}"

    return str(value)


def add_table(doc, headers, rows):

    table = doc.add_table(
        rows=1,
        cols=len(headers)
    )

    table.style = "Light Shading Accent 1"

    for i, header in enumerate(headers):
        table.rows[0].cells[i].text = str(header)

    for row in rows:

        cells = table.add_row().cells

        for i, value in enumerate(row):
            cells[i].text = str(value)

    doc.add_paragraph()

    return table


def build_report(
    kpis,
    ai_summary,
    branch_df=None,
    risk_df=None,
    loan_df=None
):

    REPORT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    doc = Document()

    # --------------------------------
    # DOCUMENT STYLING
    # --------------------------------

    section = doc.sections[0]

    section.top_margin = Inches(0.8)
    section.bottom_margin = Inches(0.8)
    section.left_margin = Inches(0.85)
    section.right_margin = Inches(0.85)

    normal_style = doc.styles["Normal"]
    normal_style.font.name = "Calibri"
    normal_style.font.size = Pt(10)

    for heading in ["Heading 1", "Heading 2"]:
        doc.styles[heading].font.color.rgb = RGBColor(
            25, 65, 110
        )

    # --------------------------------
    # TITLE
    # --------------------------------

    title = doc.add_heading(
        "BANKING FINANCIAL RISK ANALYTICS",
        level=0
    )

    title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    subtitle = doc.add_paragraph(
        "AI-Powered Financial Analysis & Management Report"
    )

    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER

    date_paragraph = doc.add_paragraph(
        f"Generated On: {datetime.now():%d %B %Y}"
    )

    date_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_paragraph(
        "Prepared using Python, Streamlit, Pandas and Ollama."
    )

    # --------------------------------
    # 1. EXECUTIVE SUMMARY
    # --------------------------------

    doc.add_heading(
        "1. Executive Summary",
        level=1
    )

    doc.add_paragraph(
        "This report provides an overview of the "
        "banking loan portfolio, repayment performance, "
        "outstanding balances and financial risk indicators. "
        "The analysis uses the uploaded banking dataset "
        "and Python-calculated financial metrics."
    )

    # --------------------------------
    # 2. KPI SUMMARY
    # --------------------------------

    doc.add_heading(
        "2. Key Performance Indicators",
        level=1
    )

    kpi_rows = []

    for key, value in kpis.items():

        kpi_rows.append(
            [
                key,
                format_value(key, value)
            ]
        )

    add_table(
        doc,
        ["KPI", "Value"],
        kpi_rows
    )

    # --------------------------------
    # 3. LOAN PORTFOLIO ANALYSIS
    # --------------------------------

    doc.add_heading(
        "3. Loan Portfolio Analysis",
        level=1
    )

    if loan_df is not None and not loan_df.empty:

        rows = []

        for _, row in loan_df.iterrows():

            rows.append([
                row["Loan_Type"],
                f"INR {row['Loan_Amount']:,.2f}"
            ])

        add_table(
            doc,
            ["Loan Type", "Total Loan Amount"],
            rows
        )

    else:

        doc.add_paragraph(
            "Loan portfolio details were not provided."
        )

    # --------------------------------
    # 4. BRANCH PERFORMANCE
    # --------------------------------

    doc.add_heading(
        "4. Branch Performance Analysis",
        level=1
    )

    if branch_df is not None and not branch_df.empty:

        rows = []

        for _, row in branch_df.iterrows():

            rows.append([
                row["Branch_Name"],
                int(row["Total_Loans"]),
                f"INR {row['Total_Loan_Amount']:,.2f}"
            ])

        add_table(
            doc,
            [
                "Branch Name",
                "Total Loans",
                "Total Loan Amount"
            ],
            rows
        )

    else:

        doc.add_paragraph(
            "Branch performance data was not provided."
        )

    # --------------------------------
    # 5. RISK DISTRIBUTION
    # --------------------------------

    doc.add_heading(
        "5. Risk Distribution",
        level=1
    )

    if risk_df is not None and not risk_df.empty:

        rows = []

        for _, row in risk_df.iterrows():

            rows.append([
                row["Risk_Category"],
                int(row["Count"])
            ])

        add_table(
            doc,
            ["Risk Category", "Repayment Records"],
            rows
        )

        doc.add_paragraph(
            "Risk distribution represents repayment "
            "record counts, not unique customer counts."
        )

    else:

        doc.add_paragraph(
            "Risk distribution data was not provided."
        )

    # --------------------------------
    # 6. AI BUSINESS ANALYSIS
    # --------------------------------

    doc.add_heading(
        "6. AI Business Insights and Recommendations",
        level=1
    )

    for line in ai_summary.splitlines():

        line = line.strip()

        if not line:
            continue

        if line.startswith("#"):
            line = line.lstrip("#").strip()

        if line.startswith(("- ", "* ")):
            doc.add_paragraph(
                line[2:],
                style="List Bullet"
            )

        else:
            doc.add_paragraph(line)

    # --------------------------------
    # 7. CONCLUSION
    # --------------------------------

    doc.add_heading(
        "7. Conclusion",
        level=1
    )

    doc.add_paragraph(
        "The analysis provides a structured view of "
        "loan portfolio performance, repayment collections "
        "and financial risk. Management can use these "
        "indicators to identify areas requiring review, "
        "monitor outstanding repayments and support "
        "data-driven decisions."
    )

    doc.add_paragraph(
        "Note: This project uses synthetic banking data. "
        "The risk categories are analytical indicators "
        "and should not be treated as official credit scores."
    )

    # --------------------------------
    # FOOTER
    # --------------------------------

    footer = section.footer.paragraphs[0]

    footer.text = (
        "Banking Financial Risk Analytics | "
        "AI Management Report"
    )

    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # --------------------------------
    # SAVE REPORT
    # --------------------------------

    file_path = REPORT_DIR / "Management_Report.docx"

    doc.save(file_path)

    return str(file_path)