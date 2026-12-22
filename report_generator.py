
import os
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors


def generate_report(
    total,
    average,
    best_product,
    best_sales,
    monthly_sales,
    ai_response
):

    os.makedirs("reports", exist_ok=True)

    report_path = "reports/sales_report.pdf"

    doc = SimpleDocTemplate(
        report_path,
        pagesize=A4
    )

    styles = getSampleStyleSheet()

    content = []

    # Report title
    content.append(
        Paragraph(
            "AI Data Analysis Assistant - Sales Report",
            styles["Title"]
        )
    )

    content.append(Spacer(1, 20))

    # Sales summary
    content.append(
        Paragraph("Sales Summary", styles["Heading2"])
    )

    summary_data = [
        ["Metric", "Value"],
        ["Total Sales", str(total)],
        ["Average Sales", str(average)],
        ["Best Product / Category", str(best_product)],
        ["Best Product Sales", str(best_sales)]
    ]

    table = Table(summary_data)

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 1, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 8)
    ]))

    content.append(table)

    content.append(Spacer(1, 20))

    # Monthly sales
    content.append(
        Paragraph("Monthly Sales", styles["Heading2"])
    )

    if hasattr(monthly_sales, "items"):

        for month, sales in monthly_sales.items():

            content.append(
                Paragraph(
                    f"{month}: {sales}",
                    styles["Normal"]
                )
            )

    else:

        content.append(
            Paragraph(
                "Monthly sales data is unavailable.",
                styles["Normal"]
            )
        )

    content.append(Spacer(1, 20))

    # AI insights
    content.append(
        Paragraph("AI Business Insights", styles["Heading2"])
    )

    ai_text = str(ai_response)

    for line in ai_text.split("\n"):

        if line.strip():

            content.append(
                Paragraph(
                    line.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"),
                    styles["Normal"]
                )
            )

            content.append(Spacer(1, 5))

    # Generate PDF
    doc.build(content)

    return report_path
