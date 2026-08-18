import io
from django.http import HttpResponse
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_RIGHT, TA_LEFT

def generate_quotation_pdf(quotation):
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36
    )

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Heading1'],
        fontSize=24,
        leading=28,
        textColor=colors.HexColor('#1E293B'),
        alignment=TA_LEFT
    )
    subtitle_style = ParagraphStyle(
        'DocSubTitle',
        parent=styles['Normal'],
        fontSize=10,
        leading=14,
        textColor=colors.HexColor('#64748B'),
        alignment=TA_LEFT
    )
    right_header_style = ParagraphStyle(
        'RightHeader',
        parent=styles['Normal'],
        fontSize=10,
        leading=14,
        textColor=colors.HexColor('#475569'),
        alignment=TA_RIGHT
    )
    section_heading = ParagraphStyle(
        'SectionHeading',
        parent=styles['Heading3'],
        fontSize=12,
        leading=16,
        textColor=colors.HexColor('#0F172A'),
        spaceAfter=6
    )
    body_style = ParagraphStyle(
        'Body',
        parent=styles['Normal'],
        fontSize=9,
        leading=13,
        textColor=colors.HexColor('#334155')
    )

    story = []

    # 1. Header (Company Branding & Quote Metadata)
    header_data = [
        [
            Paragraph("<b>CRM ENTERPRISE SOLUTIONS</b><br/>123 Business Avenue, Tech Park<br/>Mumbai, MH, India - 400001<br/>GSTIN: 27AAAAA0000A1Z5", subtitle_style),
            Paragraph(f"<font size=18 color='#2563EB'><b>COMMERCIAL QUOTATION</b></font><br/><br/><b>Quote #:</b> {quotation.quote_number}<br/><b>Date:</b> {quotation.created_at.strftime('%d %b %Y')}<br/><b>Valid Until:</b> {quotation.valid_until.strftime('%d %b %Y')}<br/><b>Version:</b> v{quotation.version}", right_header_style)
        ]
    ]
    header_table = Table(header_data, colWidths=[270, 270])
    header_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    story.append(header_table)
    story.append(Spacer(1, 15))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#CBD5E1'), spaceAfter=15))

    # 2. Bill To & Customer Info
    cust = quotation.customer
    bill_to_text = f"<b>{cust.company_name}</b><br/>Attn: {cust.contact_person}<br/>Email: {cust.email}<br/>Phone: {cust.phone or 'N/A'}<br/>{cust.address or ''}"
    
    info_data = [
        [
            Paragraph("<b>PREPARED FOR:</b>", section_heading),
            Paragraph("<b>QUOTATION DETAILS:</b>", section_heading)
        ],
        [
            Paragraph(bill_to_text, body_style),
            Paragraph(f"<b>Status:</b> {quotation.status}<br/><b>Assigned Rep:</b> {quotation.created_by.get_full_name() if quotation.created_by else 'Sales Team'}", body_style)
        ]
    ]
    info_table = Table(info_data, colWidths=[270, 270])
    info_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    story.append(info_table)
    story.append(Spacer(1, 20))

    # 3. Itemized Products Table
    table_headers = [
        Paragraph("<b>#</b>", body_style),
        Paragraph("<b>Item & Description</b>", body_style),
        Paragraph("<b>Qty</b>", body_style),
        Paragraph("<b>Unit Price ($)</b>", body_style),
        Paragraph("<b>GST Tax (%)</b>", body_style),
        Paragraph("<b>Total ($)</b>", body_style)
    ]
    
    table_rows = [table_headers]
    items = quotation.items.all()
    
    for idx, item in enumerate(items, start=1):
        item_sub = item.quantity * item.unit_price
        tax_val = item_sub * (item.tax_percentage / 100)
        tot = item_sub + tax_val
        table_rows.append([
            Paragraph(str(idx), body_style),
            Paragraph(f"<b>{item.product.name if item.product else item.description}</b><br/><font color='#64748B'>{item.description}</font>", body_style),
            Paragraph(str(item.quantity), body_style),
            Paragraph(f"{item.unit_price:,.2f}", body_style),
            Paragraph(f"{item.tax_percentage}%", body_style),
            Paragraph(f"{tot:,.2f}", body_style)
        ])

    items_table = Table(table_rows, colWidths=[25, 205, 40, 90, 80, 100])
    items_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#F1F5F9')),
        ('TEXTCOLOR', (0,0), (-1,0), colors.HexColor('#0F172A')),
        ('ALIGN', (2,0), (-1,-1), 'RIGHT'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#E2E8F0')),
    ]))
    story.append(items_table)
    story.append(Spacer(1, 15))

    # 4. Totals Calculation Table
    totals_data = [
        [Paragraph("<b>Subtotal:</b>", body_style), Paragraph(f"${quotation.subtotal:,.2f}", right_header_style)],
        [Paragraph("<b>Estimated Tax (GST):</b>", body_style), Paragraph(f"${quotation.tax_amount:,.2f}", right_header_style)],
        [Paragraph("<b>Discount:</b>", body_style), Paragraph(f"-${quotation.discount_amount:,.2f}", right_header_style)],
        [Paragraph("<font size=11><b>Grand Total:</b></font>", body_style), Paragraph(f"<font size=11 color='#16A34A'><b>${quotation.total_amount:,.2f}</b></font>", right_header_style)]
    ]
    totals_table = Table(totals_data, colWidths=[380, 160])
    totals_table.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'RIGHT'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('LINEABOVE', (0,3), (1,3), 1, colors.HexColor('#0F172A')),
    ]))
    story.append(totals_table)
    story.append(Spacer(1, 20))

    # 5. Terms & Signature
    story.append(Paragraph("<b>Terms & Conditions:</b>", section_heading))
    terms_p = Paragraph(quotation.terms_conditions.replace('\n', '<br/>'), body_style)
    story.append(terms_p)
    story.append(Spacer(1, 30))

    sig_data = [
        [
            Paragraph("________________________<br/><b>Authorized Representative</b><br/>CRM Enterprise", body_style),
            Paragraph("________________________<br/><b>Client Acceptance Signature</b><br/>Date: _______________", right_header_style)
        ]
    ]
    sig_table = Table(sig_data, colWidths=[270, 270])
    sig_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'BOTTOM')
    ]))
    story.append(sig_table)

    # Build PDF
    doc.build(story)
    pdf_value = buffer.getvalue()
    buffer.close()

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="Quotation_{quotation.quote_number}.pdf"'
    response.write(pdf_value)
    return response
