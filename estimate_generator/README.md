# 📄 Purchase Estimate Generator for Cameroon

A professional Streamlit web application for automated purchase estimate generation, designed specifically for Cameroon business operations with local standards and practices.

## ✨ Key Features

### Core Functionality
- 🔍 **Searchable Dropdown** with predefined items library (25+ items included)
- ➕ **Custom Item Addition** - temporary or permanent
- 💼 **Labour/Installation Costs** - separate section with descriptions
- 🧮 **Automatic Calculations** - real-time totals with proper hierarchy
- 📊 **Financial Summary** - Items → Labour → Subtotal → VAT → Total
- 📄 **Professional PDF Generation** - print-ready, Cameroon-compliant format
- 💾 **Items Catalog Management** - add, edit, delete predefined items
- ⚙️ **Customizable Settings** - company info, VAT rates, defaults

### Business-Ready Features
- XAF (FCFA) currency formatting with proper separators
- DD/MM/YYYY date format
- 19.25% VAT calculation (configurable)
- English language primary
- Mobile Money payment options (MTN MoMo, Orange Money)
- Local city options (Douala, Yaoundé, Bamenda, etc.)
- A4 print-ready PDF output

## 📦 What's Included

```
purchase-estimate-generator/
│
├── app.py                      # Main Streamlit application
├── items_catalog.json          # Predefined items library (25 items)
├── requirements.txt            # Python dependencies
├── README.md                   # This file
└── USER_GUIDE.md              # Comprehensive user guide
```

## 🚀 Quick Start

### Installation

1. **Install Python** (if not already installed)
   - Download Python 3.8+ from [python.org](https://www.python.org/downloads/)
   - During installation, check "Add Python to PATH"

2. **Download Application Files**
   - Save all files to a folder (e.g., `estimate-generator`)
   - Ensure all 5 files are in the same directory

3. **Install Dependencies**
   ```bash
   # Open Command Prompt/Terminal in the application folder
   pip install -r requirements.txt
   ```

4. **Run Application**
   ```bash
   streamlit run app.py
   ```

5. **Access Application**
   - Automatically opens in browser at `http://localhost:8501`
   - Or manually navigate to the URL shown in terminal

### First-Time Setup

1. **Configure Company Information**:
   - Click sidebar → "⚙️ Settings"
   - Expand "Company Information"
   - Enter your details:
     - Company Name
     - Address (City, Quarter)
     - Phone Number
     - Email
     - Tax ID
   - Click "💾 Save Configuration"

2. **Review Items Catalog**:
   - Sidebar → "📦 Manage Items Catalog"
   - Check predefined items (25 items included)
   - Add your commonly used items
   - Categories: Furniture, Electronics, Office Supplies, Building Materials, Services/Labour

3. **Create Your First Estimate**:
   - Fill in document information (vendor, buyer, dates)
   - Select items from dropdown or add custom items
   - Add labour costs if needed
   - Generate PDF!

## 📖 Usage Overview

### Creating an Estimate (5 Simple Steps)

1. **Document Information** (Section 1)
   - Estimate number (auto-generated)
   - Dates
   - Vendor details
   - Buyer details
   - Payment terms

2. **Add Items** (Section 2)
   - **Option A**: Select from dropdown of predefined items
     - Prices auto-fill but are editable
     - Searchable dropdown
   - **Option B**: Choose "➕ Add Custom Item"
     - Enter new item name
     - Set price
   - Enter quantity
   - Click "➕ Add Item"

3. **Labour Costs** (Section 3 - Optional)
   - Check "Include Labour/Installation Costs"
   - Enter description and cost
   - Auto-updates totals

4. **Additional Costs** (Section 4 - Optional)
   - Delivery/Transport costs
   - Discounts
   - Notes/Terms

5. **Generate PDF** (Section 5)
   - Review financial summary
   - Click "📥 Generate PDF Estimate"
   - Download professional PDF

### Managing Predefined Items

**Add Item to Catalog**:
```
Sidebar → Manage Items Catalog
↓
Enter item details (name, category, price)
↓
Click "➕ Add to Catalog"
↓
Item appears in dropdown immediately
```

**Delete Item from Catalog**:
```
Sidebar → Manage Items Catalog
↓
Scroll to "Current Catalog Items"
↓
Click 🗑️ next to item
```

## 🧮 How Calculations Work

The application follows this exact calculation hierarchy:

```
1. Items Subtotal        = Sum of all items (Qty × Price)
2. + Labour Cost         = (if applicable)
3. = Subtotal            = Items + Labour
4. + VAT (19.25%)        = Subtotal × 19.25%
5. + Delivery            = (if applicable)
6. - Discount            = (if applicable)
7. = GENERAL TOTAL       = Final amount due
```

**Example**:
```
5 × Desks @ 125,000      = 625,000 XAF
5 × Chairs @ 90,000      = 450,000 XAF
                         ─────────────
Items Subtotal           = 1,075,000 XAF
Labour (Installation)    = 150,000 XAF
                         ─────────────
Subtotal                 = 1,225,000 XAF
VAT (19.25%)             = 235,812 XAF
                         ═════════════
GENERAL TOTAL            = 1,460,812 XAF
```

## 📄 PDF Output Format

Generated PDFs include:

**Header Section**:
- Company name, address, contacts
- Tax ID
- Document title: "PURCHASE ESTIMATE"

**Document Details**:
- Estimate number and dates
- Vendor information
- Buyer information
- Payment terms

**Items Table**:
- No. | Description | Qty | Unit Price | Total

**Financial Summary**:
- Items Subtotal
- Labour (if applicable)
- Subtotal
- VAT calculation
- Optional costs
- **GENERAL TOTAL** (bold, highlighted)

**Footer**:
- Terms & conditions
- Valid until date
- Payment methods
- Delivery information
- Signature line

## 🔧 Configuration Files

### items_catalog.json
Stores predefined items:
```json
{
  "items": [
    {
      "name": "Professional Desk",
      "category": "Furniture",
      "default_price": 125000
    }
  ]
}
```

### company_config.json
Auto-created on first save:
```json
{
  "company_name": "Your Company Name",
  "address": "Bamenda, North-West Region",
  "phone": "+237 6XX XXX XXX",
  "email": "info@yourcompany.cm",
  "tax_id": "MXXXXXXXXX",
  "vat_rate": 19.25,
  "default_validity_days": 30
}
```

## 💡 Tips & Best Practices

### Efficiency Tips
- ✅ Add frequently used items to catalog first
- ✅ Use predefined items to save time
- ✅ Set standard payment terms in configuration
- ✅ Review prices monthly

### Accuracy Tips
- ✅ Always check Summary section before generating PDF
- ✅ Verify vendor and buyer names
- ✅ Double-check labour cost amounts
- ✅ Ensure VAT rate is correct (19.25% standard)

### Professional Estimates
- ✅ Fill in all document information fields
- ✅ Use clear, descriptive item names
- ✅ Add detailed notes/terms
- ✅ Set appropriate validity period (standard: 30 days)

## 🐛 Troubleshooting

### Application Won't Start
```bash
# Check Python version (need 3.8+)
python --version

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall

# Try running with python3 explicitly
python3 -m streamlit run app.py
```

### "Cannot add item" Error
- Ensure item name is not empty
- If using custom item, type name in text field
- Check quantity is at least 1

### PDF Generation Fails
- Verify vendor name and buyer name are filled
- Ensure at least one item is added
- Check reportlab is installed: `pip list | grep reportlab`

### Items Not Saving
- Check `items_catalog.json` exists in same folder
- Ensure file has write permissions
- Verify JSON format is valid

### Configuration Not Persisting
- Click "💾 Save Configuration" button
- Check `company_config.json` is created
- Ensure application folder has write permissions

## 📊 Technical Details

### Dependencies
- **streamlit** - Web application framework
- **pandas** - Data management
- **reportlab** - PDF generation

### System Requirements
- Python 3.8 or higher
- 2GB RAM minimum
- 100MB disk space
- Modern web browser (Chrome, Firefox, Safari, Edge)

### Browser Compatibility
- ✅ Chrome/Edge (Recommended)
- ✅ Firefox
- ✅ Safari
- ⚠️ Internet Explorer (Not supported)

## 🌍 Cameroon-Specific Features

- **Currency**: XAF (Central African CFA Franc) with proper formatting
- **Date Format**: DD/MM/YYYY (e.g., 29/11/2025)
- **VAT Rate**: 19.25% (configurable)
- **Cities**: Predefined list (Douala, Yaoundé, Bamenda, Garoua, Bafoussam)
- **Payment Methods**: Bank Transfer, Cash, Mobile Money (MTN MoMo, Orange Money)
- **Language**: English primary
- **Paper Size**: A4 (standard in Cameroon)

## 🚀 Deployment Options

### Local Deployment (Recommended)
```bash
streamlit run app.py
```
- Runs on your computer
- Fast and reliable
- Data stays local
- No internet required after installation

### Cloud Deployment (Optional)
Can deploy to:
- **Streamlit Cloud** (free tier available)
- **Heroku**
- **AWS/Azure/GCP**

See [Streamlit deployment docs](https://docs.streamlit.io/streamlit-community-cloud/deploy-your-app) for details.

## 📝 File Management

### Backup Important Files
Regularly backup these files:
- `items_catalog.json` - Your item library
- `company_config.json` - Company settings

### Data Storage
- Items catalog: `items_catalog.json`
- Configuration: `company_config.json`
- Both files created automatically in app directory

## 🔐 Security Considerations

- Application runs locally by default
- No data transmitted externally
- Files stored on your computer
- Use standard file permissions
- Back up catalog regularly

## 📞 Support

### Documentation
- `USER_GUIDE.md` - Comprehensive user guide
- `README.md` - This file

### Common Questions
1. **How many items can I add?** - Up to 50 items per estimate
2. **Can I edit prices?** - Yes, catalog prices are defaults but editable
3. **Is internet required?** - Only for initial installation
4. **Can multiple users share catalog?** - Yes, if using shared folder
5. **Can I change VAT rate?** - Yes, in Settings → Company Information

## 🎯 Success Metrics

Application designed to:
- ✅ Reduce estimate creation time to under 2 minutes
- ✅ Generate professional, print-ready PDFs
- ✅ Handle 50+ line items per estimate
- ✅ Work reliably without crashes
- ✅ Be intuitive for non-technical users
- ✅ Produce consistent, error-free calculations

## 🔄 Version History

**Version 1.0** (Current)
- Initial release
- 25 predefined items
- Searchable dropdown with custom item support
- Labour cost section
- PDF generation with proper calculation hierarchy
- Items catalog management
- Configuration persistence

## 📄 License

Open source - free to use and modify for business purposes.

## 🙏 Acknowledgments

Built for procurement operations in Cameroon with focus on:
- Local business practices
- Cameroon documentation standards
- Common payment methods (Mobile Money)
- Regional city options
- XAF currency formatting

---

**Ready to streamline your estimate creation process!**

Start the application with: `streamlit run app.py`

For detailed usage instructions, see `USER_GUIDE.md`