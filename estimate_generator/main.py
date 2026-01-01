import streamlit as st
import pandas as pd
import json
import os
from datetime import datetime, timedelta
from io import BytesIO
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib.enums import TA_CENTER, TA_RIGHT, TA_LEFT

# ==================== CONFIGURATION ====================

ITEMS_CATALOG_FILE = "items_catalog.json"
CONFIG_FILE = "company_config.json"

# Default company configuration
DEFAULT_CONFIG = {
    "company_name": "Your Company Name",
    "address": "Bamenda, North-West Region",
    "phone": "+237 6XX XXX XXX",
    "email": "info@yourcompany.cm",
    "tax_id": "MXXXXXXXXX",
    "vat_rate": 0.0,
    "default_validity_days": 30
}

# ==================== HELPER FUNCTIONS ====================

def load_items_catalog():
    """Load items catalog from JSON file"""
    if os.path.exists(ITEMS_CATALOG_FILE):
        try:
            with open(ITEMS_CATALOG_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return {"items": []}
    return {"items": []}

def save_items_catalog(catalog):
    """Save items catalog to JSON file"""
    with open(ITEMS_CATALOG_FILE, 'w', encoding='utf-8') as f:
        json.dump(catalog, f, indent=2, ensure_ascii=False)

def load_config():
    """Load company configuration"""
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return DEFAULT_CONFIG
    return DEFAULT_CONFIG

def save_config(config):
    """Save company configuration"""
    with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
        json.dump(config, f, indent=2, ensure_ascii=False)

def format_currency(amount):
    """Format number as XAF currency"""
    return f"{amount:,.0f} XAF".replace(",", " ")

def generate_estimate_number():
    """Generate estimate number in format EST-YYYY-XXX"""
    year = datetime.now().year
    # In production, this should track the last number used
    return f"EST-{year}-{datetime.now().strftime('%m%d%H%M')[-3:]}"

# ==================== PDF GENERATION ====================

def create_pdf(estimate_data, config):
    """Generate PDF document for purchase estimate"""
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, topMargin=15*mm, bottomMargin=15*mm)
    elements = []
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=18,
        textColor=colors.HexColor('#1a1a1a'),
        spaceAfter=6,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    header_style = ParagraphStyle(
        'Header',
        parent=styles['Normal'],
        fontSize=10,
        textColor=colors.HexColor('#333333'),
        alignment=TA_CENTER
    )
    
    # Header Section
    elements.append(Paragraph(config['company_name'].upper(), title_style))
    elements.append(Paragraph(f"{config['address']} | Phone: {config['phone']}", header_style))
    if config.get('email'):
        elements.append(Paragraph(f"Email: {config['email']} | Tax ID: {config['tax_id']}", header_style))
    elements.append(Spacer(1, 10*mm))
    
    # Document Title
    doc_title = ParagraphStyle('DocTitle', parent=styles['Heading1'], fontSize=16, 
                               alignment=TA_CENTER, textColor=colors.HexColor('#0066cc'),
                               fontName='Helvetica-Bold')
    elements.append(Paragraph("PURCHASE ESTIMATE", doc_title))
    elements.append(Spacer(1, 8*mm))
    
    # Estimate Info and Vendor Info (Side by side)
    # info_data = [
    #     ['Estimate No:', estimate_data['estimate_number'], 'Vendor/Supplier:', estimate_data['vendor_name']],
    #     ['Date:', estimate_data['estimate_date'], 'Tax ID:', estimate_data.get('vendor_tax_id', 'N/A')],
    #     ['Valid Until:', estimate_data['valid_until'], 'Location:', estimate_data.get('vendor_location', 'N/A')],
    #     ['Buyer:', estimate_data['buyer_name'], 'Payment:', estimate_data.get('payment_terms', 'Bank Transfer')]
    # ]
    
    # info_table = Table(info_data, colWidths=[30*mm, 50*mm, 35*mm, 55*mm])
    # info_table.setStyle(TableStyle([
    #     ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
    #     ('FONTNAME', (2, 0), (2, -1), 'Helvetica-Bold'),
    #     ('FONTSIZE', (0, 0), (-1, -1), 9),
    #     ('TEXTCOLOR', (0, 0), (-1, -1), colors.HexColor('#333333')),
    #     ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    #     ('LEFTPADDING', (0, 0), (-1, -1), 0),
    #     ('RIGHTPADDING', (0, 0), (-1, -1), 5),
    # ]))
    # elements.append(info_table)
    # elements.append(Spacer(1, 8*mm))
    
    # Items Table
    items_data = [['No.', 'Description', 'Qty', 'Unit Price (XAF)', 'Total (XAF)']]
    
    for idx, item in enumerate(estimate_data['items'], 1):
        items_data.append([
            str(idx),
            item['name'],
            str(item['quantity']),
            f"{item['unit_price']:,.0f}".replace(",", " "),
            f"{item['total']:,.0f}".replace(",", " ")
        ])
    
    items_table = Table(items_data, colWidths=[15*mm, 75*mm, 20*mm, 35*mm, 35*mm])
    items_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#8FE7B0")),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('ALIGN', (1, 0), (1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
        ('TOPPADDING', (0, 0), (-1, 0), 8),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f5f5f5')])
    ]))
    elements.append(items_table)
    elements.append(Spacer(1, 6*mm))
    
    # Financial Summary
    summary_data = []
    
    # Items Subtotal
    summary_data.append(['Items Subtotal:', format_currency(estimate_data['items_subtotal'])])
    
    # Labour (if applicable)
    if estimate_data.get('labour_cost', 0) > 0:
        labour_desc = estimate_data.get('labour_description', 'Labour/Installation')
        summary_data.append([f'{labour_desc}:', format_currency(estimate_data['labour_cost'])])
        summary_data.append(['Subtotal (Items + Labour):', format_currency(estimate_data['subtotal'])])
    else:
        # If no labour, subtotal equals items subtotal
        pass
    
    # VAT
    if estimate_data.get('vat_amount', 0) > 0:
        summary_data.append([f"VAT ({config['vat_rate']}%):", format_currency(estimate_data['vat_amount'])])
    
    # Optional costs
    if estimate_data.get('delivery_cost', 0) > 0:
        summary_data.append(['Delivery Costs:', format_currency(estimate_data['delivery_cost'])])
    
    if estimate_data.get('discount', 0) > 0:
        summary_data.append(['Discount:', f"- {format_currency(estimate_data['discount'])}"])
    
    # Grand Total
    summary_data.append(['', ''])  # Spacer
    summary_data.append(['GENERAL TOTAL:', format_currency(estimate_data['general_total'])])
    
    summary_table = Table(summary_data, colWidths=[130*mm, 50*mm])
    summary_table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (0, -1), 'RIGHT'),
        ('ALIGN', (1, 0), (1, -1), 'RIGHT'),
        ('FONTNAME', (0, 0), (0, -3), 'Helvetica'),
        ('FONTNAME', (0, -2), (-1, -2), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -3), 10),
        ('FONTSIZE', (0, -2), (-1, -2), 13),
        ('TEXTCOLOR', (0, -2), (-1, -2), colors.HexColor('#0066cc')),
        ('LINEABOVE', (0, -2), (-1, -2), 2, colors.HexColor('#0066cc')),
        ('TOPPADDING', (0, -2), (-1, -2), 8),
        ('BOTTOMPADDING', (0, -2), (-1, -2), 8),
    ]))
    elements.append(summary_table)
    elements.append(Spacer(1, 10*mm))
    
    # Footer - Terms and Conditions
    footer_style = ParagraphStyle('Footer', parent=styles['Normal'], fontSize=8, 
                                  textColor=colors.HexColor('#666666'))
    
    if estimate_data.get('notes'):
        elements.append(Paragraph(f"<b>Notes:</b> {estimate_data['notes']}", footer_style))
        elements.append(Spacer(1, 3*mm))
    
    elements.append(Paragraph("<b>Terms & Conditions:</b>", footer_style))
    elements.append(Paragraph(f"• This estimate is valid until {estimate_data['valid_until']}", footer_style))
    elements.append(Paragraph(f"• Payment Method: {estimate_data.get('payment_terms', 'Bank Transfer or Mobile Money (MTN MoMo / Orange Money)')}", footer_style))
    elements.append(Paragraph(f"• Delivery Location: {estimate_data.get('delivery_location', 'As specified')}", footer_style))
    elements.append(Spacer(1, 8*mm))
    
    # Signature
    elements.append(Paragraph("_________________________", footer_style))
    elements.append(Paragraph("Authorized Signature & Stamp", footer_style))
    
    # Build PDF
    doc.build(elements)
    buffer.seek(0)
    return buffer

# ==================== STREAMLIT APP ====================

def main():
    st.set_page_config(page_title="Purchase Estimate Generator", layout="wide", page_icon="📄")
    
    # Initialize session state
    if 'estimate_items' not in st.session_state:
        st.session_state.estimate_items = []
    if 'catalog' not in st.session_state:
        st.session_state.catalog = load_items_catalog()
    if 'config' not in st.session_state:
        st.session_state.config = load_config()
    
    # Sidebar for configuration
    with st.sidebar:
        st.header("⚙️ Settings")
        
        with st.expander("Company Information", expanded=False):
            st.session_state.config['company_name'] = st.text_input("Company Name", 
                                                                     value=st.session_state.config['company_name'])
            st.session_state.config['address'] = st.text_input("Address", 
                                                                value=st.session_state.config['address'])
            st.session_state.config['phone'] = st.text_input("Phone", 
                                                              value=st.session_state.config['phone'])
            st.session_state.config['email'] = st.text_input("Email", 
                                                              value=st.session_state.config['email'])
            st.session_state.config['tax_id'] = st.text_input("Tax ID", 
                                                               value=st.session_state.config['tax_id'])
            st.session_state.config['vat_rate'] = st.number_input("VAT Rate (%)", 
                                                                   value=st.session_state.config['vat_rate'],
                                                                   min_value=0.0, max_value=100.0, step=0.25)
            
            if st.button("💾 Save Configuration"):
                save_config(st.session_state.config)
                st.success("Configuration saved!")
        
        with st.expander("📦 Manage Items Catalog", expanded=False):
            st.subheader("Add New Predefined Item")
            new_item_name = st.text_input("Item Name", key="new_item_name")
            new_item_category = st.selectbox("Category", 
                                            ["Furniture", "Electronics", "Office Supplies", 
                                             "Building Materials", "Services/Labour", "Other"],
                                            key="new_category")
            new_item_price = st.number_input("Default Price (XAF)", min_value=0.0, step=100.0, 
                                            key="new_price")
            
            if st.button("➕ Add to Catalog"):
                if new_item_name:
                    st.session_state.catalog['items'].append({
                        "name": new_item_name,
                        "category": new_item_category,
                        "default_price": new_item_price
                    })
                    save_items_catalog(st.session_state.catalog)
                    st.success(f"Added '{new_item_name}' to catalog!")
                    st.rerun()
                else:
                    st.error("Please enter item name")
            
            st.divider()
            st.subheader("Current Catalog Items")
            if st.session_state.catalog['items']:
                for idx, item in enumerate(st.session_state.catalog['items']):
                    col1, col2 = st.columns([3, 1])
                    with col1:
                        st.text(f"{item['name']} - {format_currency(item['default_price'])}")
                    with col2:
                        if st.button("🗑️", key=f"del_{idx}"):
                            st.session_state.catalog['items'].pop(idx)
                            save_items_catalog(st.session_state.catalog)
                            st.rerun()
            else:
                st.info("No items in catalog. Add some above!")
        
        st.divider()
        st.markdown("**📚 User Guide**")
        st.markdown("""
        1. Fill in document details
        2. Select items from dropdown or add custom
        3. Add labour costs if needed
        4. Review calculations
        5. Generate PDF
        """)
    
    # Main content
    st.title("📄 Purchase Estimate Generator")
    st.markdown("*Automated estimate creation for Cameroon business operations*")
    
    # Document Information
    st.header("1️⃣ Document Information")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        estimate_number = st.text_input("Estimate Number", value=generate_estimate_number())
        estimate_date = st.date_input("Estimate Date", value=datetime.now())
        valid_until = st.date_input("Valid Until", 
                                     value=datetime.now() + timedelta(days=st.session_state.config['default_validity_days']))
    
    with col2:
        vendor_name = st.text_input("Vendor/Supplier Name *", placeholder="Company ABC Ltd")
        vendor_tax_id = st.text_input("Vendor Tax ID", placeholder="MXXXXXXXXX")
        vendor_location = st.selectbox("Vendor Location", 
                                       ["Douala", "Yaoundé", "Bamenda", "Garoua", "Bafoussam", "Other"])
    
    with col3:
        buyer_name = st.text_input("Buyer/Department/Enterprise *", placeholder="Your Company/Department")
        payment_terms = st.selectbox("Payment Terms", 
                                     ["Bank Transfer", "Cash", "Mobile Money (MTN MoMo)", 
                                      "Mobile Money (Orange Money)", "Bank Transfer or Mobile Money"])
        delivery_location = st.text_input("Delivery Location", placeholder="City, Quarter")
    
    st.divider()
    
    # Items Section
    st.header("2️⃣ Add Items")
    
    col1, col2, col3, col4 = st.columns([3, 1, 2, 2])
    
    with col1:
        # Create item options list
        catalog_items = [item['name'] for item in st.session_state.catalog['items']]
        item_options = ["➕ Add Custom Item"] + catalog_items
        
        selected_item = st.selectbox("Select Item", item_options, key="item_selector")
    
    # If custom item is selected, show text input
    if selected_item == "➕ Add Custom Item":
        custom_item_name = st.text_input("Enter Custom Item Name", key="custom_item")
        item_name = custom_item_name
        default_price = 0.0
    else:
        item_name = selected_item
        # Get default price from catalog
        matching_items = [item for item in st.session_state.catalog['items'] if item['name'] == selected_item]
        default_price = matching_items[0]['default_price'] if matching_items else 0.0
    
    with col2:
        quantity = st.number_input("Quantity", min_value=1, value=1, step=1, key="quantity")
    
    with col3:
        unit_price = st.number_input("Unit Price (XAF)", min_value=0.0, value=float(default_price), 
                                     step=100.0, key="unit_price")
    
    with col4:
        total_price = quantity * unit_price
        st.metric("Total", format_currency(total_price))
    
    col_add, col_clear = st.columns([1, 4])
    with col_add:
        if st.button("➕ Add Item", use_container_width=True):
            if item_name:
                st.session_state.estimate_items.append({
                    'name': item_name,
                    'quantity': quantity,
                    'unit_price': unit_price,
                    'total': total_price
                })
                st.success(f"Added: {item_name}")
                st.rerun()
            else:
                st.error("Please enter item name")
    
    # Display added items
    if st.session_state.estimate_items:
        st.subheader("Added Items")
        items_df = pd.DataFrame(st.session_state.estimate_items)
        items_df['unit_price_formatted'] = items_df['unit_price'].apply(lambda x: format_currency(x))
        items_df['total_formatted'] = items_df['total'].apply(lambda x: format_currency(x))
        
        display_df = items_df[['name', 'quantity', 'unit_price_formatted', 'total_formatted']].copy()
        display_df.columns = ['Item Name', 'Quantity', 'Unit Price', 'Total']
        
        st.dataframe(display_df, use_container_width=True, hide_index=False)
        
        col1, col2 = st.columns([1, 4])
        with col1:
            if st.button("🗑️ Clear All Items"):
                st.session_state.estimate_items = []
                st.rerun()
        
        with col2:
            item_to_remove = st.selectbox("Remove Item", 
                                         [f"{i+1}. {item['name']}" for i, item in enumerate(st.session_state.estimate_items)],
                                         key="remove_selector")
            if st.button("Remove Selected"):
                idx = int(item_to_remove.split('.')[0]) - 1
                st.session_state.estimate_items.pop(idx)
                st.rerun()
    
    st.divider()
    
    # Labour/Installation Section
    st.header("3️⃣ Labour & Installation (Optional)")
    include_labour = st.checkbox("Include Labour/Installation Costs")
    
    labour_cost = 0.0
    labour_description = ""
    
    if include_labour:
        col1, col2 = st.columns([2, 1])
        with col1:
            labour_description = st.text_input("Labour Description", 
                                              value="Labour/Installation",
                                              placeholder="e.g., Office installation, Electrical work")
        with col2:
            labour_cost = st.number_input("Labour Cost (XAF)", min_value=0.0, step=1000.0, 
                                         key="labour_cost")
    
    st.divider()
    
    # Additional Costs
    st.header("4️⃣ Additional Costs (Optional)")
    col1, col2 = st.columns(2)
    
    with col1:
        delivery_cost = st.number_input("Delivery/Transport Costs (XAF)", min_value=0.0, step=1000.0)
    
    with col2:
        discount = st.number_input("Discount (XAF)", min_value=0.0, step=1000.0)
    
    notes = st.text_area("Notes / Terms & Conditions (Optional)", 
                        placeholder="Additional terms, conditions, or notes...")
    
    st.divider()
    
    # Financial Summary
    st.header("5️⃣ Financial Summary")
    
    if st.session_state.estimate_items:
        items_subtotal = sum(item['total'] for item in st.session_state.estimate_items)
        subtotal = items_subtotal + labour_cost
        vat_amount = subtotal * (st.session_state.config['vat_rate'] / 100)
        general_total = subtotal + vat_amount + delivery_cost - discount
        
        col1, col2 = st.columns([2, 1])
        
        with col2:
            st.metric("Items Subtotal", format_currency(items_subtotal))
            if labour_cost > 0:
                st.metric(f"{labour_description}", format_currency(labour_cost))
                st.metric("Subtotal (Items + Labour)", format_currency(subtotal))
            st.metric(f"VAT ({st.session_state.config['vat_rate']}%)", format_currency(vat_amount))
            if delivery_cost > 0:
                st.metric("Delivery Costs", format_currency(delivery_cost))
            if discount > 0:
                st.metric("Discount", f"- {format_currency(discount)}")
            st.markdown("---")
            st.metric("**GENERAL TOTAL**", format_currency(general_total), 
                     help="Final amount due")
        
        # Generate PDF Button
        st.divider()
        
        if vendor_name and buyer_name:
            if st.button("📥 Generate PDF Estimate", type="primary", use_container_width=True):
                estimate_data = {
                    'estimate_number': estimate_number,
                    'estimate_date': estimate_date.strftime('%d/%m/%Y'),
                    'valid_until': valid_until.strftime('%d/%m/%Y'),
                    'vendor_name': vendor_name,
                    'vendor_tax_id': vendor_tax_id,
                    'vendor_location': vendor_location,
                    'buyer_name': buyer_name,
                    'payment_terms': payment_terms,
                    'delivery_location': delivery_location,
                    'items': st.session_state.estimate_items,
                    'items_subtotal': items_subtotal,
                    'labour_cost': labour_cost,
                    'labour_description': labour_description,
                    'subtotal': subtotal,
                    'vat_amount': vat_amount,
                    'delivery_cost': delivery_cost,
                    'discount': discount,
                    'general_total': general_total,
                    'notes': notes
                }
                
                try:
                    pdf_buffer = create_pdf(estimate_data, st.session_state.config)
                    
                    st.success("✅ PDF Generated Successfully!")
                    st.download_button(
                        label="📄 Download PDF",
                        data=pdf_buffer,
                        file_name=f"Estimate_{estimate_number}_{estimate_date.strftime('%Y%m%d')}.pdf",
                        mime="application/pdf",
                        use_container_width=True
                    )
                except Exception as e:
                    st.error(f"Error generating PDF: {str(e)}")
        else:
            st.warning("⚠️ Please fill in Vendor Name and Buyer Name to generate PDF")
    
    else:
        st.info("Add items to see financial summary and generate PDF")

if __name__ == "__main__":
    main()