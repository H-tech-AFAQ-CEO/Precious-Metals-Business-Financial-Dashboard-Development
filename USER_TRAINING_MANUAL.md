# 🏆 AuRUM ERP - User Training Manual

## 📚 Table of Contents

1. [System Overview](#system-overview)
2. [Dashboard Navigation](#dashboard-navigation)
3. [Core Features](#core-features)
4. [Risk Management](#risk-management)
5. [Daily Operations](#daily-operations)
6. [Reports & Analytics](#reports--analytics)
7. [Troubleshooting](#troubleshooting)

---

## 🎯 System Overview

### What is AuRUM ERP?
AuRUM ERP is a comprehensive financial dashboard designed specifically for precious metals trading businesses. It provides real-time tracking, analysis, and risk management for all your gold trading operations.

### Key Benefits
- **Real-time Visibility**: See all your positions at a glance
- **Risk Management**: Automatic alerts for at-risk positions
- **Multi-Currency Support**: Handle transactions in USD, AED, EUR, GBP, CHF
- **Regulatory Compliance**: Complete audit trail for all transactions
- **Professional Reporting**: Executive-ready dashboards and reports

### Financial Scale (Sample Data)
- **Total Assets**: $34.9 Million
- **Gold Inventory**: 444.6 kg across 3 vaults
- **Bank Accounts**: 8 accounts in 5 currencies
- **Customer Positions**: 6 active customers
- **Foreign Counterparties**: 4 international partners

---

## 🧭 Dashboard Navigation

### Main Interface
The dashboard consists of 8 main sections accessible via the left sidebar:

#### 1. Dashboard Overview 📊
**Purpose**: Complete financial snapshot
**Key Metrics**:
- Total Assets Under Management
- Gold Inventory Value
- Cash & Bank Balances
- Customer Exposure
- Foreign Account Values

**How to Use**:
- This is your main landing page
- Shows KPI cards with key financial metrics
- Displays risk alerts for at-risk positions
- Auto-refreshes every 2 hours

#### 2. Positions ⚖️
**Purpose**: Summary of all open positions
**Features**:
- Cash position counts and values
- Gold inventory summaries
- Customer position overview
- Risk status indicators

**How to Use**:
- Get quick overview of all position types
- Navigate to detailed sections for more information
- Monitor total exposure across all categories

#### 3. Cash & Bank 🏦
**Purpose**: Detailed cash and bank account management
**Features**:
- Multi-currency account balances
- Transaction-weighted average FX rates
- USD conversions
- Inflow/outflow tracking

**How to Use**:
- Review all bank and cash positions
- Monitor currency exposure
- Check transaction history
- Verify USD valuations

#### 4. Foreign Accounts 🌍
**Purpose**: International counterparty management
**Features**:
- Foreign partner balances
- Multi-currency tracking
- Weighted average rate calculations
- Partner categorization (Gold Buyer, Partner)

**How to Use**:
- Monitor international positions
- Track foreign currency exposure
- Review counterparty balances
- Manage partner relationships

#### 5. Gold Inventory 🏆
**Purpose**: Vault and gold position management
**Features**:
- Vault location tracking (KS, MH, MTMO)
- Quantity and value tracking
- Average acquisition prices
- Unrealized P&L calculations

**How to Use**:
- Monitor gold holdings by vault
- Track acquisition costs
- Review market valuations
- Analyze performance by location

#### 6. Customer Exposure 👥
**Purpose**: Customer position and risk management
**Features**:
- Per-customer gold positions
- Stop-loss level monitoring
- P&L tracking
- Risk alerts and warnings

**How to Use**:
- Monitor customer positions
- Check stop-loss levels
- Review customer P&L
- Manage risk exposure

#### 7. FX Rates Analysis 💱
**Purpose**: Currency rate analysis and trends
**Features**:
- Transaction-weighted average rates
- Volatility tracking
- Transaction volume analysis
- Historical rate trends

**How to Use**:
- Analyze FX rate movements
- Monitor currency volatility
- Review transaction patterns
- Optimize currency exposure

#### 8. Audit Log 📋
**Purpose**: System activity and compliance tracking
**Features**:
- Complete transaction history
- User activity tracking
- Data modification logs
- Compliance reporting

**How to Use**:
- Review system changes
- Track user activities
- Generate compliance reports
- Investigate discrepancies

---

## 💼 Core Features

### Transaction-Weighted Average Calculations

**What it is**: Unlike systems that use real-time FX rates, AuRUM ERP uses actual transaction history to calculate weighted average rates.

**Formula**: 
```
Weighted Average = Σ(Transaction Amount × FX Rate) ÷ Σ(Transaction Amount)
```

**Why it matters**:
- Reflects actual cost basis
- More accurate for financial reporting
- Eliminates market volatility noise
- Better for risk management

### Multi-Currency Support

**Supported Currencies**:
- **USD** - US Dollar ($)
- **AED** - UAE Dirham (د.إ)
- **EUR** - Euro (€)
- **GBP** - British Pound (£)
- **CHF** - Swiss Franc (Fr)

**How it works**:
- Each transaction recorded in original currency
- Automatic USD conversion using weighted averages
- Real-time USD valuations for all positions
- Currency exposure tracking

### Gold Position Management

**Vault Locations**:
- **KS** - Karama Storage (Dubai)
- **MH** - Marina House (Dubai)  
- **MTMO** - Metals Trading Market (Dubai)

**Tracking Features**:
- Quantity in kilograms
- Average acquisition price
- Current market valuation
- Unrealized P&L

---

## ⚠️ Risk Management

### Stop-Loss Logic

**Threshold**: 20% below average acquisition price

**Calculation**:
```
Stop Level = Average Acquisition Price × 0.80
```

**Risk Indicators**:
- 🟢 **SAFE**: Position above stop level
- 🟡 **MONITOR**: Position within 5% of stop level
- 🔴 **AT RISK**: Position at or below stop level

### Customer Risk Monitoring

**Risk Metrics**:
- **Exposure USD**: Absolute P&L amount
- **P&L Percentage**: Return on investment
- **Stop Level**: 20% threshold price
- **Margin Call**: Distance from stop level

**Alert System**:
- Red badges on navigation for at-risk positions
- Alert banners on dashboard
- Detailed risk analysis in customer section

### Daily Risk Review Process

1. **Check Dashboard** for red alerts
2. **Review Customer Exposure** section
3. **Monitor FX volatility** in FX analysis
4. **Verify stop-loss levels** are appropriate
5. **Document risk decisions** in audit log

---

## 🔄 Daily Operations

### Morning Routine (5 minutes)

1. **Start System**
   ```bash
   cd aurum-erp
   ./start.sh
   ```

2. **Access Dashboard**
   - Open browser to http://localhost:5000
   - Wait for data to load (2 seconds)

3. **Review Alerts**
   - Check for red warning badges
   - Review alert banners
   - Note any at-risk positions

4. **Verify Data**
   - Check total assets value
   - Review gold inventory
   - Monitor cash positions

### Throughout the Day

1. **Monitor Refresh**: Data auto-refreshes every 2 hours
2. **Manual Refresh**: Click refresh button if needed
3. **Risk Monitoring**: Check for new risk alerts
4. **Transaction Entry**: Future feature for manual entries

### End of Day (5 minutes)

1. **Review Positions**: Check all position values
2. **Risk Assessment**: Note any new at-risk positions
3. **Backup Data**: Optional database backup
4. **System Shutdown**: Press Ctrl+C in terminal

---

## 📊 Reports & Analytics

### Key Performance Indicators

**Financial Metrics**:
- Total Assets Under Management
- Gold Inventory Value
- Cash Position Value
- Customer Exposure
- Foreign Account Value

**Risk Metrics**:
- At-Risk Position Count
- Total Exposure Amount
- Stop-Loss Breach Count
- FX Volatility Index

**Operational Metrics**:
- Transaction Volume
- Account Activity
- System Performance
- Data Refresh Status

### Executive Dashboard

**Purpose**: High-level overview for management
**Updates**: Every 2 hours automatically
**Export**: Screenshot or print for reports

### Detailed Analytics

**FX Analysis**:
- Currency volatility trends
- Transaction volume patterns
- Rate movement history
- Exposure optimization opportunities

**Customer Analytics**:
- Position concentration
- P&L performance
- Risk distribution
- Credit utilization

---

## 🛠️ Troubleshooting

### Common Issues

#### Dashboard Not Loading
**Symptoms**: Blank screen, loading spinner
**Solutions**:
1. Check internet connection
2. Clear browser cache
3. Restart the application
4. Verify Python is running

#### Data Not Updating
**Symptoms**: Old data showing, refresh not working
**Solutions**:
1. Click manual refresh button
2. Check system time
3. Restart application
4. Verify database connection

#### Risk Alerts Not Showing
**Symptoms**: Expected alerts not displayed
**Solutions**:
1. Verify stop-loss calculations
2. Check customer positions
3. Review FX rate data
4. Refresh dashboard

#### Performance Issues
**Symptoms**: Slow loading, laggy interface
**Solutions**:
1. Close other browser tabs
2. Check computer memory
3. Restart application
4. Verify database size

### Error Messages

**"Database Locked"**
- Wait 30 seconds and retry
- Restart the application
- Check for other users

**"Connection Refused"**
- Verify application is running
- Check port 5000 availability
- Restart the application

**"Invalid Data"**
- Refresh the page
- Clear browser cache
- Restart application

### Getting Help

**Self-Service**:
1. Check this manual
2. Review CLIENT_HANDOVER.md
3. Try basic troubleshooting steps

**Contact Support**:
- **Email**: support@aurum-erp.com
- **Phone**: +971-4-AURUM-ERP
- **Emergency**: 24/7 hotline available

**Information to Provide**:
1. Error message text
2. Steps to reproduce
3. Browser and version
4. Operating system

---

## 🎯 Best Practices

### Daily Operations
- **Start system before market opens**
- **Review alerts immediately**
- **Monitor risk throughout day**
- **Backup data regularly**

### Risk Management
- **Set appropriate stop-loss levels**
- **Monitor FX volatility**
- **Review customer concentrations**
- **Document risk decisions**

### Data Quality
- **Verify transaction accuracy**
- **Reconcile positions regularly**
- **Review audit logs**
- **Maintain backup schedules**

### Security
- **Use secure networks**
- **Limit system access**
- **Regular password changes** (when implemented)
- **Monitor audit logs**

---

## 📚 Quick Reference

### Keyboard Shortcuts
- **F5**: Refresh dashboard
- **Ctrl+R**: Hard refresh
- **Ctrl+P**: Print dashboard

### Important Formulas
- **Weighted Average FX**: Σ(Amount × Rate) ÷ Σ(Amount)
- **Stop Level**: Average Price × 0.80
- **Exposure**: |Market Value - Cost Basis|
- **P&L %**: (P&L ÷ Cost Basis) × 100

### Contact Information
- **Support**: support@aurum-erp.com
- **Phone**: +971-4-AURUM-ERP
- **Emergency**: 24/7 hotline

---

## ✅ Training Checklist

- [ ] Understand dashboard navigation
- [ ] Can read all financial metrics
- [ ] Know how to identify risk alerts
- [ ] Can perform daily operations
- [ ] Understand FX rate calculations
- [ ] Can troubleshoot basic issues
- [ ] Know when to contact support
- [ ] Can backup and restore data

**Congratulations! You're now ready to use AuRUM ERP effectively!** 🎉

---

*For technical documentation, see README.md and CLIENT_HANDOVER.md*
