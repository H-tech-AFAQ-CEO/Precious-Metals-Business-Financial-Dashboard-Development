# 🏆 AuRUM ERP - Installation & Setup Guide

## 📦 Quick Installation (5 Minutes)

### Step 1: System Check
Ensure you have Python 3.8+ installed:
```bash
python3 --version
# Should show: Python 3.8.x or higher
```

### Step 2: Extract Files
1. Create a folder named `aurum-erp` on your computer
2. Extract all project files into this folder
3. Ensure you have all these files:
   - `app.py`
   - `database.py`
   - `calculations.py`
   - `index.html`
   - `requirements.txt`
   - `start.sh` (macOS/Linux) or use `python app.py` (Windows)

### Step 3: Install Dependencies
```bash
# Navigate to project folder
cd aurum-erp

# Install required packages
pip3 install -r requirements.txt
```

### Step 4: Start System
```bash
# On macOS/Linux
./start.sh

# On Windows (if start.sh doesn't work)
python app.py
```

### Step 5: Access Dashboard
Open your web browser and go to: **http://localhost:5000**

---

## 🔧 Alternative Setup Methods

### Method A: Manual Setup
```bash
# 1. Create virtual environment (recommended)
python3 -m venv aurum-env
source aurum-env/bin/activate  # macOS/Linux
# aurum-env\Scripts\activate   # Windows

# 2. Install dependencies
pip install -r requirements.txt

# 3. Initialize database (first time only)
python3 database.py

# 4. Start application
python app.py
```

### Method B: Development Setup
```bash
# For developers who want to modify the system
git clone <repository-url>
cd precious-metals-financial-dashboard
pip install -r requirements.txt
python app.py
```

---

## 📊 First Time Setup

### Database Initialization
The system automatically creates a database with sample data on first run:
- **Total Assets**: $34.9M
- **Gold Inventory**: 444.6 kg
- **Sample Transactions**: 120+
- **Customer Accounts**: 6
- **Bank Accounts**: 8

### Verify Installation
1. Dashboard loads without errors
2. All navigation sections work
3. Data displays correctly
4. Refresh button functions

---

## 🚨 Troubleshooting

### Common Issues & Solutions

#### Issue: "Python not found"
**Solution**: Install Python 3.8+ from python.org

#### Issue: "Port 5000 already in use"
**Solution**: Change port in app.py line 252:
```python
app.run(debug=True, port=5001)  # Use different port
```

#### Issue: "Database error"
**Solution**: Recreate database:
```bash
rm precious_metals_erp.db
python3 database.py
```

#### Issue: "Dependencies not found"
**Solution**: Install manually:
```bash
pip install Flask==2.3.3
pip install Werkzeug==2.3.7
```

#### Issue: "Blank white screen"
**Solution**: Clear browser cache and restart

---

## 📱 Mobile Access

### Access from Other Devices
1. Find your computer's IP address:
   ```bash
   # macOS/Linux
   ifconfig | grep "inet "
   
   # Windows
   ipconfig
   ```

2. Start server with external access:
   ```python
   # In app.py, ensure this line:
   app.run(debug=True, host='0.0.0.0', port=5000)
   ```

3. Access from mobile/tablet:
   ```
   http://YOUR_IP_ADDRESS:5000
   ```

---

## 🔒 Security Setup

### Basic Security (Recommended)
1. **Firewall**: Allow only trusted IPs to access port 5000
2. **Network**: Use secure internal network
3. **Backup**: Regular database backups

### Advanced Security (Future)
1. **HTTPS**: Install SSL certificate
2. **Authentication**: Add user login system
3. **VPN**: Secure remote access

---

## 📋 Daily Operations

### Starting the System
1. Open terminal/command prompt
2. Navigate to aurum-erp folder
3. Run: `./start.sh` or `python app.py`
4. Open browser to http://localhost:5000

### Stopping the System
1. Go to terminal window
2. Press: `Ctrl+C`

### Backup Data
```bash
# Create backup folder
mkdir backups

# Backup database
cp precious_metals_erp.db backups/backup_$(date +%Y%m%d).db
```

---

## 📞 Support Contact

### Getting Help
- **Documentation**: Read CLIENT_HANDOVER.md
- **Email**: support@aurum-erp.com
- **Emergency**: +971-4-AURUM-ERP

### Report Issues
Include this information:
1. Operating system
2. Python version
3. Error message
4. Steps to reproduce

---

## ✅ Installation Checklist

- [ ] Python 3.8+ installed
- [ ] All files extracted correctly
- [ ] Dependencies installed
- [ ] Database created with sample data
- [ ] Dashboard loads at http://localhost:5000
- [ ] All navigation sections work
- [ ] Data displays correctly
- [ ] Refresh button functions
- [ ] Mobile access tested (optional)

**When all items checked, installation is complete!** 🎉

---

## 🎯 Next Steps

1. **Explore Dashboard**: Navigate through all 8 sections
2. **Review Sample Data**: Understand the financial metrics
3. **Customize Settings**: Adjust theme and preferences
4. **Team Training**: Train your team on system usage
5. **Regular Operations**: Start using for daily business

---

*For complete documentation, see CLIENT_HANDOVER.md*
