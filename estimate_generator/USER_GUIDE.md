# Purchase Estimate Generator - User Guide

## 📋 Table of Contents
1. [Installation & Setup](#installation--setup)
2. [Getting Started](#getting-started)
3. [Using Predefined Items](#using-predefined-items)
4. [Adding Custom Items](#adding-custom-items)
5. [Managing Labour Costs](#managing-labour-costs)
6. [Understanding Calculations](#understanding-calculations)
7. [Managing Items Catalog](#managing-items-catalog)
8. [Generating PDF Estimates](#generating-pdf-estimates)
9. [Troubleshooting](#troubleshooting)

---

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Step 1: Install Required Packages
```bash
pip install -r requirements.txt
```

### Step 2: Create Required Files
Place these files in the same directory:
- `app.py` (main application)
- `items_catalog.json` (predefined items)
- `requirements.txt` (dependencies)

### Step 3: Run the Application
```bash
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`

---

## Getting Started

### Initial Configuration
1. **Open Settings** - Click the sidebar (⚙️ Settings)
2. **Update Company Information**:
   - Company Name
   - Address (City, Quarter)
   - Phone Number
   - Email
   - Tax ID
   - VAT Rate (default: 19.25%)
3. **Click "💾 Save Configuration"** to persist your settings

### First Estimate
The main interface has 5 sections:
1. Document Information
2. Add Items
3. Labour & Installation (Optional)
4. Additional Costs (Optional)
5. Financial Summary

---

## Using Predefined Items

### How to Select Predefined Items

1. **Locate the "Select Item" Dropdown**
   - Found in Section 2️⃣ "Add Items"
   - Contains all items from your catalog

2. **Search for Items**:
   - Click the dropdown
   - Start typing the item name
   - The list filters automatically
   - Example: Type "desk" to find "Professional Desk"

3. **Select an Item**:
   - Click on the item name
   - Default price auto-fills (but is editable)
   - Enter quantity
   - Total price calculates automatically

4. **Add to Estimate**:
   - Click "➕ Add Item" button
   - Item appears in the items table below

### Benefits of Predefined Items
- ✅ Faster data entry
- ✅ Consistent pricing
- ✅ No typing errors
- ✅ Searchable dropdown

---

## Adding Custom Items

### Temporary Custom Items (Single Use)

**When to Use**: For one-time items that won't be used again

**Steps**:
1. In the "Select Item" dropdown, choose **"➕ Add Custom Item"**
2. A text input field appears: "Enter Custom Item Name"
3. Type the item name (e.g., "Special Equipment Rental")
4. Enter quantity and unit price
5. Click "➕ Add Item"

**Note**: This item is only used for this estimate and won't be saved to the catalog.

### Permanent Custom Items (Add to Catalog)

**When to Use**: For items you'll use frequently

**Steps**:
1. Open sidebar → **"📦 Manage Items Catalog"**
2. Fill in the form:
   - **Item Name**: The product/service name
   - **Category**: Choose appropriate category
   - **Default Price**: Standard price in XAF
3. Click **"➕ Add to Catalog"**
4. Item is saved and appears in dropdown immediately

**Example**:
```
Item Name: Custom Software License
Category: Electronics
Default Price: 450000
```

After adding, "Custom Software License" appears in all dropdown lists.

---

## Managing Labour Costs

### When to Include Labour
Labour costs are separate from items and represent:
- Installation services
- Setup fees
- Technical work
- Construction labour
- Any service-based charges

### How to Add Labour Costs

1. **Enable Labour Section**:
   - Check ☑️ "Include Labour/Installation Costs"

2. **Enter Details**:
   - **Labour Description**: What work is being done
     - Examples: "Office installation", "Electrical work", "Assembly service"
   - **Labour Cost**: Amount in XAF

3. **How Labour Affects Calculations**:
   - Labour is added AFTER items subtotal
   - VAT (19.25%) is calculated on (Items + Labour)
   - Shows as separate line in PDF

### Calculation Example
```
Items Subtotal:        1,000,000 XAF
Labour (Installation):   150,000 XAF
Subtotal:              1,150,000 XAF
VAT (19.25%):            221,375 XAF
GENERAL TOTAL:         1,371,375 XAF
```

---

## Understanding Calculations

### Calculation Hierarchy

The application calculates totals in this exact order:

```
1. Items Subtotal = Sum of all (Quantity × Unit Price)
2. Labour Cost = (if applicable)
3. Subtotal = Items Subtotal + Labour
4. VAT = Subtotal × 19.25%
5. Delivery Costs = (if applicable)
6. Discount = (if applicable, subtracted)
7. GENERAL TOTAL = Subtotal + VAT + Delivery - Discount
```

### Example Calculation Breakdown

**Items**:
- 5 × Professional Desk @ 125,000 = 625,000 XAF
- 5 × Ergonomic Chair @ 90,000 = 450,000 XAF
- 10 × Monitor @ 75,000 = 750,000 XAF

**Calculation**:
```
Items Subtotal:           1,825,000 XAF
Labour (Installation):      150,000 XAF
─────────────────────────────────────
Subtotal:                 1,975,000 XAF
VAT (19.25%):               380,187 XAF
Delivery:                    50,000 XAF
Discount:                  -100,000 XAF
═════════════════════════════════════
GENERAL TOTAL:            2,305,187 XAF
```

### Live Calculation Display
- All totals update in real-time
- Section 5️⃣ shows complete breakdown
- Each item's total appears immediately
- General Total is prominently displayed

---

## Managing Items Catalog

### View Current Catalog Items

1. Open sidebar → **"📦 Manage Items Catalog"**
2. Scroll to "Current Catalog Items"
3. See list of all predefined items with prices

### Add New Item to Catalog

**Steps**:
1. Fill in the form at top of catalog manager:
   - Item Name
   - Category (dropdown)
   - Default Price
2. Click **"➕ Add to Catalog"**
3. Success message appears
4. Item immediately available in dropdown

### Delete Item from Catalog

1. Find item in "Current Catalog Items" list
2. Click **🗑️** button next to the item
3. Item removed immediately
4. Changes saved automatically

### Categories Available
- Furniture
- Electronics
- Office Supplies
- Building Materials
- Services/Labour
- Other

### Best Practices
- ✅ Keep catalog organized by category
- ✅ Use clear, descriptive item names
- ✅ Update prices regularly
- ✅ Remove obsolete items
- ✅ Add commonly used items first

---

## Generating PDF Estimates

### Prerequisites for PDF Generation
Before generating, ensure you have:
- ✅ At least one item added
- ✅ Vendor name filled in
- ✅ Buyer name filled in

### Steps to Generate PDF

1. **Complete All Sections**:
   - Section 1: Document Information
   - Section 2: Add Items
   - Sections 3-4: Optional costs (if applicable)

2. **Review Summary**:
   - Check Section 5 calculations
   - Verify all amounts are correct

3. **Click "📥 Generate PDF Estimate"**:
   - Large blue button at bottom
   - PDF generates in seconds

4. **Download PDF**:
   - "📄 Download PDF" button appears
   - Click to save file
   - Filename: `Estimate_EST-2025-XXX_YYYYMMDD.pdf`

### PDF Document Contents

The generated PDF includes:

**Header**:
- Company name and address
- Contact information
- Tax ID

**Document Details**:
- Estimate number
- Date and validity period
- Vendor information
- Buyer information
- Payment terms

**Items Table**:
- Number
- Description
- Quantity
- Unit Price
- Total Amount

**Financial Summary**:
- Items Subtotal
- Labour (if applicable)
- Subtotal
- VAT calculation
- Optional costs
- **GENERAL TOTAL** (highlighted)

**Footer**:
- Terms & conditions
- Payment methods
- Delivery information
- Signature line

### PDF Features
- ✅ Professional business format
- ✅ Print-ready (A4 size)
- ✅ Compliant with Cameroon standards
- ✅ English language
- ✅ Proper XAF currency formatting
- ✅ DD/MM/YYYY date format

---

## Troubleshooting

### Common Issues

#### 1. "Please fill in Vendor Name and Buyer Name"
**Problem**: Required fields are empty  
**Solution**: Fill in both Vendor Name and Buyer Name in Section 1

#### 2. Cannot Add Item
**Problem**: Item name is empty  
**Solution**: 
- If using predefined item, ensure it's selected
- If using custom item, enter name in text field

#### 3. Items Not Appearing in Dropdown
**Problem**: Catalog file not loaded  
**Solution**: 
- Ensure `items_catalog.json` is in same folder as `app.py`
- Check file is valid JSON format
- Restart the application

#### 4. Calculations Seem Wrong
**Problem**: Unexpected totals  
**Solution**: 
- Check VAT rate in Settings (should be 19.25%)
- Verify all item quantities and prices
- Remember VAT applies to Items + Labour

#### 5. PDF Download Fails
**Problem**: Error generating PDF  
**Solution**: 
- Check all required fields are filled
- Ensure reportlab is installed: `pip install reportlab`
- Check items list is not empty

#### 6. Custom Items Lost After Refresh
**Problem**: Temporary custom items disappear  
**Solution**: 
- This is expected behavior for temporary items
- To keep items, add them to catalog via sidebar

#### 7. Configuration Not Saving
**Problem**: Settings reset after restart  
**Solution**: 
- Click "💾 Save Configuration" button
- Ensure write permissions in application folder
- Check `company_config.json` file is created

### Performance Tips
- ✅ Keep catalog under 100 items for best performance
- ✅ Clear old estimates regularly
- ✅ Use predefined items when possible
- ✅ Close unused browser tabs

### Getting Help
If issues persist:
1. Check all files are in correct location
2. Verify Python version (3.8+)
3. Reinstall dependencies: `pip install -r requirements.txt --force-reinstall`
4. Check browser console for errors (F12)

---

## Tips for Efficient Use

### Speed Up Estimate Creation
1. **Pre-populate Catalog**: Add all commonly used items to catalog
2. **Use Templates**: Save common estimate configurations
3. **Keyboard Navigation**: Use Tab key to move between fields
4. **Copy Estimates**: Note estimate numbers for reference

### Maintain Accuracy
1. **Regular Price Updates**: Review catalog prices monthly
2. **Verify Calculations**: Always check Summary section
3. **Standard Terms**: Set default payment terms in notes
4. **Review Before PDF**: Double-check all fields

### Professional Estimates
1. **Complete Information**: Fill all fields including optional ones
2. **Clear Descriptions**: Use descriptive item names
3. **Proper Formatting**: Let application handle currency formatting
4. **Valid Periods**: Standard is 30 days from creation date

---

## Appendix: Keyboard Shortcuts

- **Tab**: Move to next field
- **Shift + Tab**: Move to previous field
- **Enter**: Confirm selection in dropdowns
- **Ctrl/Cmd + R**: Refresh page (clears unsaved data!)

---

## Support & Feedback

For questions or improvements:
- Use the application and note any issues
- Keep backup of `items_catalog.json`
- Document any custom modifications

---

*Version 1.0 - Created for Cameroon Procurement Operations*