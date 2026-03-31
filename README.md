# AuRUM ERP - Precious Metals Financial Dashboard

A professional-grade financial dashboard and back-office ERP system specifically designed for precious metals trading businesses. This system provides comprehensive tracking, analysis, and risk management for gold trading operations with multi-currency support and transaction-weighted average calculations.

## 🏆 Features

### Core Financial Management
- **Multi-Currency Cash & Bank Tracking**: Track balances per currency, bank, and cash accounts
- **Transaction-Weighted Average FX Rates**: Uses actual transaction history for USD conversion (not real-time system rates)
- **Foreign Accounts & Counterparties**: Manage balances with foreign accounts, gold buyers, and partners
- **Gold Inventory & Vault Tracking**: Monitor gold positions across multiple vault locations (KS, MH, MTMO)

### Risk Management
- **Customer Gold Positions**: Per-customer tracking with average price and USD valuation
- **Stop-Loss Logic**: Automatic risk calculation at 20% exposure threshold
- **Consolidated Exposure Reports**: Comprehensive risk analysis across all customers
- **Real-time Risk Alerts**: Immediate notification when positions approach stop levels

### Analytics & Reporting
- **FX Rate Analysis**: Volatility tracking, transaction volumes, and rate trends
- **Audit Logging**: Complete transaction history with user tracking
- **Performance Metrics**: P&L calculations, unrealized gains, and position analytics
- **Auto-Refresh**: Data updates every 2 hours automatically

## 🚀 Technology Stack

### Backend
- **Python 3.8+**: Core application language
- **Flask**: Lightweight web framework
- **SQLite**: Reliable database with transaction support
- **SQLAlchemy**: Database ORM (optional for future scaling)

### Frontend
- **HTML5/CSS3/JavaScript**: Modern responsive design
- **Font Awesome**: Professional icon library
- **Google Fonts**: Premium typography (Syne, JetBrains Mono, Inter)

### Performance & SEO
- **SEO Optimized**: Meta tags, structured data, and semantic HTML
- **Fast Loading**: Optimized assets and lazy loading
- **Mobile Responsive**: Works on all device sizes
- **Dark/Light Theme**: User preference support

## 📊 Database Schema

The system uses a comprehensive SQLite database with the following key tables:

- **currencies**: Supported currencies (USD, AED, EUR, GBP, CHF)
- **banks**: Bank and cash account information
- **cash_transactions**: All cash inflows/outflows with FX rates
- **vaults**: Gold storage locations
- **gold_inventory**: Current gold holdings by vault
- **gold_transactions**: Historical gold transactions
- **customers**: Customer information and credit limits
- **customer_gold_positions**: Current customer positions
- **foreign_counterparties**: International partners and buyers
- **audit_log**: Complete system audit trail

## 🛠 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip package manager
- Git (for cloning)

### Quick Start

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd precious-metals-financial-dashboard
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Initialize the database**
   ```bash
   python database.py
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Access the dashboard**
   Open your browser and navigate to `http://localhost:5000`

## 📈 Usage Guide

### Dashboard Overview
The main dashboard provides:
- Total assets under management
- Gold inventory valuation
- Cash and bank positions
- Foreign account balances
- Customer exposure metrics
- Risk alerts and notifications

### Navigation Sections

1. **Dashboard**: Overview of all financial positions
2. **Positions**: Summary of all open positions
3. **Cash & Bank**: Detailed cash and bank balances
4. **Foreign Accounts**: International counterparty balances
5. **Gold Inventory**: Vault positions and valuations
6. **Customer Exposure**: Per-customer risk analysis
7. **FX Rates**: Currency rate analysis and trends
8. **Audit Log**: System activity and transaction history

### Key Calculations

#### Transaction-Weighted Average FX Rate
```
Weighted Average = Σ(Transaction Amount × FX Rate) / Σ(Transaction Amount)
```

#### Customer Risk Calculation
```
Stop Level = Average Acquisition Price × 0.80
Exposure = |Current Market Value - Cost Basis|
At Risk = Current Price ≤ Stop Level
```

#### Gold Valuation
```
USD Value = Quantity (kg) × Current Market Price (/kg)
Unrealized P&L = (Current Price - Acquisition Price) × Quantity
```

## 🔧 Configuration

### Database Settings
- Database file: `precious_metals_erp.db`
- Auto-backup: Recommended daily
- Max connections: 10 (configurable)

### Refresh Settings
- Auto-refresh interval: 2 hours (7200000ms)
- Manual refresh: Available via UI button
- Cache duration: 5 minutes for API responses

### FX Rate Sources
Currently uses historical transaction data. Future versions may include:
- Real-time FX API integration
- Manual rate override capability
- Historical rate import from external sources

## 📝 API Endpoints

### Primary Endpoints
- `GET /api/dashboard` - Complete dashboard data
- `GET /api/cash-positions` - Cash and bank positions
- `GET /api/foreign-accounts` - Foreign counterparty data
- `GET /api/gold-inventory` - Gold vault positions
- `GET /api/customer-positions` - Customer exposure data
- `GET /api/fx-analysis` - FX rate analytics
- `GET /api/audit-log` - System audit trail
- `GET /api/health` - System health check

### Response Format
All endpoints return JSON with the following structure:
```json
{
  "data": [...],
  "meta": {
    "timestamp": "2024-03-31T12:00:00Z",
    "total_records": 100
  }
}
```

## 🔒 Security Considerations

### Data Protection
- Database encryption recommended for production
- User authentication system (future enhancement)
- Role-based access controls (planned)
- Audit logging for all data modifications

### Network Security
- HTTPS/SSL certificates for production
- API rate limiting (recommended)
- Input validation and sanitization
- SQL injection prevention (parameterized queries)

## 🚀 Performance Optimization

### Database Optimization
- Indexed columns for fast queries
- Connection pooling for high traffic
- Regular vacuum and analyze operations
- Query result caching

### Frontend Performance
- Lazy loading for large datasets
- Pagination for audit logs
- Compressed static assets
- CDN integration (recommended)

## 🔄 Backup & Recovery

### Database Backup
```bash
# Manual backup
sqlite3 precious_metals_erp.db ".backup backup_$(date +%Y%m%d_%H%M%S).db"

# Automated backup script (recommended)
python backup_script.py
```

### Recovery Procedures
1. Stop the application
2. Replace database file with backup
3. Restart application
4. Verify data integrity

## 🐛 Troubleshooting

### Common Issues

1. **Database locked error**
   - Check for hanging connections
   - Restart the application
   - Verify disk space

2. **Slow dashboard loading**
   - Check database indexes
   - Clear browser cache
   - Verify network connectivity

3. **Incorrect FX calculations**
   - Verify transaction data integrity
   - Check currency codes
   - Recalculate weighted averages

### Debug Mode
Enable debug mode for detailed error information:
```python
app.run(debug=True, port=5000)
```

## 📞 Support

For technical support and questions:
- Check the troubleshooting section
- Review audit logs for error details
- Verify database integrity
- Check system health endpoint

## 🗺 Roadmap

### Version 2.5 (Planned)
- User authentication system
- Role-based access controls
- Real-time FX rate integration
- Advanced reporting module

### Version 3.0 (Future)
- Multi-tenant support
- API for third-party integrations
- Mobile application
- Cloud deployment support

## 📄 License

This project is proprietary software. All rights reserved.

## 🤝 Contributing

This is a closed-source project. Please contact the development team for contribution guidelines.

---

**AuRUM ERP v2.4** - Professional Precious Metals Trading Platform
*Built with precision for the global gold trading community*
