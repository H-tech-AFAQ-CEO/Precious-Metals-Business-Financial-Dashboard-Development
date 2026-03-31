# 🏆 AuRUM ERP - Technical Support Guide

## 🔧 System Architecture

### Technology Stack
- **Backend**: Python 3.8+ with Flask framework
- **Database**: SQLite with ACID compliance
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **Server**: Built-in Flask development server
- **Architecture**: Monolithic application with modular design

### File Structure
```
aurum-erp/
├── app.py                    # Main Flask application
├── database.py              # Database schema and initialization
├── calculations.py          # Financial calculation engine
├── index.html              # User interface
├── requirements.txt        # Python dependencies
├── start.sh               # Startup script
├── precious_metals_erp.db  # SQLite database (auto-generated)
└── Documentation/
    ├── CLIENT_HANDOVER.md
    ├── INSTALLATION_GUIDE.md
    ├── USER_TRAINING_MANUAL.md
    └── TECHNICAL_SUPPORT.md
```

### Database Schema
- **12 tables** with proper relationships
- **Foreign key constraints** for data integrity
- **Indexes** on frequently queried columns
- **Audit logging** for compliance

---

## 🚀 Deployment Options

### Option 1: Local Development (Current)
**Best for**: Testing, small teams, single user
**Requirements**: Python 3.8+, 4GB RAM
**Setup**: Run `./start.sh`
**Access**: http://localhost:5000

### Option 2: Network Deployment
**Best for**: Small teams, shared access
**Requirements**: Local network, static IP
**Setup**: Modify `app.py` to use `host='0.0.0.0'`
**Access**: http://[IP_ADDRESS]:5000

### Option 3: Cloud Deployment
**Best for**: Production, multiple users, remote access
**Requirements**: Cloud server (AWS, Azure, GCP)
**Setup**: Deploy with Docker or direct server setup
**Access**: https://your-domain.com

### Option 4: Enterprise Deployment
**Best for**: Large organizations, high security
**Requirements**: Load balancer, SSL, authentication
**Setup**: Multi-server architecture with database cluster
**Access**: Corporate network with VPN

---

## 🔒 Security Configuration

### Current Security Features
- **Input Validation**: All user inputs sanitized
- **SQL Injection Prevention**: Parameterized queries
- **XSS Protection**: Output encoding in templates
- **CSRF Protection**: Flask-WTF integration (future)

### Recommended Security Enhancements

#### 1. Authentication System
```python
# Example: Add user authentication
from flask_login import LoginManager, login_required

@app.route('/dashboard')
@login_required
def dashboard():
    # Protected dashboard
```

#### 2. HTTPS/SSL Setup
```bash
# Generate SSL certificate
openssl req -x509 -newkey rsa:4096 -keyout key.pem -out cert.pem -days 365

# Update app.py
app.run(ssl_context=('cert.pem', 'key.pem'))
```

#### 3. Environment Variables
```python
# .env file
DATABASE_URL=sqlite:///precious_metals_erp.db
SECRET_KEY=your-secret-key-here
DEBUG=False

# app.py
from dotenv import load_dotenv
load_dotenv()
```

#### 4. Rate Limiting
```python
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

limiter = Limiter(app, key_func=get_remote_address)

@app.route('/api/dashboard')
@limiter.limit("10 per minute")
def dashboard():
    # Rate-limited endpoint
```

---

## 📊 Performance Optimization

### Database Optimization

#### 1. Indexing Strategy
```sql
-- Add indexes for better performance
CREATE INDEX idx_cash_transactions_date ON cash_transactions(transaction_date);
CREATE INDEX idx_customer_positions_customer ON customer_gold_positions(customer_id);
CREATE INDEX idx_gold_inventory_vault ON gold_inventory(vault_id);
```

#### 2. Query Optimization
```python
# Use efficient queries
cursor.execute('''
    SELECT columns FROM table
    WHERE indexed_column = ?
    ORDER BY date_column DESC
    LIMIT 100
''', (value,))
```

#### 3. Connection Pooling
```python
# Implement connection pooling for high traffic
from sqlalchemy import create_engine
from sqlalchemy.pool import StaticPool

engine = create_engine(
    'sqlite:///precious_metals_erp.db',
    poolclass=StaticPool,
    connect_args={'check_same_thread': False},
    pool_pre_ping=True
)
```

### Frontend Optimization

#### 1. Caching Strategy
```javascript
// Implement client-side caching
const cache = new Map();
const CACHE_DURATION = 5 * 60 * 1000; // 5 minutes

async function cachedFetch(url) {
    const cached = cache.get(url);
    if (cached && Date.now() - cached.timestamp < CACHE_DURATION) {
        return cached.data;
    }
    
    const response = await fetch(url);
    const data = await response.json();
    cache.set(url, { data, timestamp: Date.now() });
    return data;
}
```

#### 2. Lazy Loading
```javascript
// Implement lazy loading for large datasets
function loadMoreData() {
    const offset = document.querySelectorAll('.data-row').length;
    fetch(`/api/data?offset=${offset}&limit=50`)
        .then(response => response.json())
        .then(data => appendDataToTable(data));
}
```

#### 3. Compression
```python
# Enable gzip compression
from flask_compress import Compress

app = Flask(__name__)
Compress(app)
```

---

## 🔍 Monitoring & Logging

### Application Logging

#### 1. Enhanced Logging Configuration
```python
import logging
from logging.handlers import RotatingFileHandler

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s %(levelname)s %(name)s %(message)s',
    handlers=[
        RotatingFileHandler('logs/app.log', maxBytes=10485760, backupCount=5),
        logging.StreamHandler()
    ]
)

# Custom error handler
@app.errorhandler(Exception)
def handle_exception(e):
    app.logger.error(f"Unhandled exception: {e}")
    return jsonify({'error': 'Internal server error'}), 500
```

#### 2. Performance Monitoring
```python
import time
from functools import wraps

def timing_decorator(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        start_time = time.time()
        result = f(*args, **kwargs)
        end_time = time.time()
        app.logger.info(f"{f.__name__} executed in {end_time - start_time:.2f}s")
        return result
    return decorated_function

@app.route('/api/dashboard')
@timing_decorator
def dashboard():
    # Monitored endpoint
```

#### 3. Health Check Endpoint
```python
@app.route('/api/health/detailed')
def detailed_health():
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'database': check_database_health(),
        'memory': check_memory_usage(),
        'disk_space': check_disk_space(),
        'active_connections': get_active_connections()
    })
```

### Database Monitoring

#### 1. Database Health Check
```python
def check_database_health():
    try:
        with get_db_cursor() as cursor:
            cursor.execute('SELECT COUNT(*) FROM cash_transactions')
            count = cursor.fetchone()[0]
            return {'status': 'healthy', 'transaction_count': count}
    except Exception as e:
        return {'status': 'error', 'message': str(e)}
```

#### 2. Performance Metrics
```python
def get_database_metrics():
    with get_db_cursor() as cursor:
        cursor.execute('''
            SELECT 
                name,
                COUNT(*) as row_count,
                (SELECT COUNT(*) FROM sqlite_master WHERE type='index' AND tbl_name=name) as index_count
            FROM sqlite_master 
            WHERE type='table' AND name NOT LIKE 'sqlite_%'
            GROUP BY name
        ''')
        return cursor.fetchall()
```

---

## 🔄 Backup & Recovery

### Automated Backup Script

#### 1. Daily Backup Script
```bash
#!/bin/bash
# backup.sh

BACKUP_DIR="/path/to/backups"
DB_FILE="precious_metals_erp.db"
DATE=$(date +%Y%m%d_%H%M%S)

# Create backup directory
mkdir -p $BACKUP_DIR

# Backup database
cp $DB_FILE "$BACKUP_DIR/backup_$DATE.db"

# Compress backup
gzip "$BACKUP_DIR/backup_$DATE.db"

# Clean old backups (keep 30 days)
find $BACKUP_DIR -name "backup_*.db.gz" -mtime +30 -delete

echo "Backup completed: backup_$DATE.db.gz"
```

#### 2. Database Integrity Check
```bash
#!/bin/bash
# integrity_check.sh

DB_FILE="precious_metals_erp.db"

# Check database integrity
sqlite3 $DB_FILE "PRAGMA integrity_check;"

# Optimize database
sqlite3 $DB_FILE "VACUUM;"

# Analyze query performance
sqlite3 $DB_FILE "ANALYZE;"

echo "Database maintenance completed"
```

### Recovery Procedures

#### 1. Database Restoration
```bash
#!/bin/bash
# restore.sh

BACKUP_FILE=$1
DB_FILE="precious_metals_erp.db"

if [ -z "$BACKUP_FILE" ]; then
    echo "Usage: ./restore.sh backup_file.db.gz"
    exit 1
fi

# Stop application
pkill -f "python app.py"

# Backup current database
mv $DB_FILE "$DB_FILE.backup.$(date +%Y%m%d_%H%M%S)"

# Restore from backup
gunzip -c $BACKUP_FILE > $DB_FILE

# Verify integrity
sqlite3 $DB_FILE "PRAGMA integrity_check;"

echo "Database restored from $BACKUP_FILE"
```

#### 2. Data Recovery Script
```python
# recovery.py
import sqlite3
import json
from datetime import datetime

def export_data():
    """Export all data to JSON format"""
    conn = sqlite3.connect('precious_metals_erp.db')
    cursor = conn.cursor()
    
    tables = ['currencies', 'banks', 'cash_transactions', 'customers', 
              'customer_gold_positions', 'gold_inventory', 'foreign_accounts']
    
    data = {}
    for table in tables:
        cursor.execute(f"SELECT * FROM {table}")
        columns = [description[0] for description in cursor.description]
        data[table] = [dict(zip(columns, row)) for row in cursor.fetchall()]
    
    with open(f'backup_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json', 'w') as f:
        json.dump(data, f, indent=2, default=str)
    
    conn.close()
    print("Data exported successfully")

if __name__ == "__main__":
    export_data()
```

---

## 🐛 Debugging Guide

### Common Issues & Solutions

#### 1. Database Connection Issues
**Symptoms**: "Database locked", "Connection refused"
**Debug Steps**:
```python
# Check database connection
from database import get_db_connection
try:
    conn = get_db_connection()
    print("Database connection successful")
    conn.close()
except Exception as e:
    print(f"Database connection failed: {e}")
```

#### 2. Calculation Errors
**Symptoms**: Incorrect totals, wrong FX rates
**Debug Steps**:
```python
# Debug calculation engine
from calculations import CalculationEngine

# Test individual functions
positions = CalculationEngine.calculate_cash_bank_positions()
print(f"Cash positions: {len(positions)}")

# Check specific calculation
for pos in positions:
    print(f"{pos['account']}: {pos['balance']} @ {pos['weighted_avg_rate']}")
```

#### 3. Frontend Issues
**Symptoms**: UI not updating, JavaScript errors
**Debug Steps**:
```javascript
// Add console logging
console.log('Loading dashboard data...');
fetch('/api/dashboard')
    .then(response => {
        console.log('Response status:', response.status);
        return response.json();
    })
    .then(data => {
        console.log('Dashboard data:', data);
        // Process data
    })
    .catch(error => {
        console.error('Dashboard error:', error);
    });
```

### Debug Mode Configuration

#### 1. Enable Debug Mode
```python
# In app.py
if __name__ == '__main__':
    app.run(debug=True, port=5000, host='0.0.0.0')
```

#### 2. Development Configuration
```python
# config.py
import os

class DevelopmentConfig:
    DEBUG = True
    TESTING = False
    DATABASE_URI = 'sqlite:///precious_metals_erp.db'
    LOG_LEVEL = 'DEBUG'

class ProductionConfig:
    DEBUG = False
    TESTING = False
    DATABASE_URI = 'sqlite:///precious_metals_erp.db'
    LOG_LEVEL = 'INFO'

config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}
```

---

## 📈 Scaling Considerations

### Database Scaling

#### 1. Migration to PostgreSQL
```python
# database_postgresql.py
import psycopg2
from psycopg2.extras import RealDictCursor

def get_postgres_connection():
    return psycopg2.connect(
        host='localhost',
        database='aurum_erp',
        user='aurum_user',
        password='secure_password',
        cursor_factory=RealDictCursor
    )
```

#### 2. Database Connection Pool
```python
from psycopg2.pool import ThreadedConnectionPool

pool = ThreadedConnectionPool(
    minconn=1,
    maxconn=20,
    host='localhost',
    database='aurum_erp',
    user='aurum_user',
    password='secure_password'
)
```

### Application Scaling

#### 1. Multi-Process Deployment
```bash
# Using Gunicorn
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

#### 2. Load Balancer Setup
```nginx
# nginx.conf
upstream aurum_erp {
    server 127.0.0.1:5000;
    server 127.0.0.1:5001;
    server 127.0.0.1:5002;
}

server {
    listen 80;
    server_name your-domain.com;
    
    location / {
        proxy_pass http://aurum_erp;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

---

## 📞 Support Procedures

### Ticket System Integration

#### 1. Error Reporting
```python
# error_reporting.py
import requests
import traceback

def report_error(error, user_context=None):
    error_data = {
        'timestamp': datetime.now().isoformat(),
        'error_type': type(error).__name__,
        'error_message': str(error),
        'traceback': traceback.format_exc(),
        'user_context': user_context,
        'version': '2.4.0'
    }
    
    try:
        requests.post('https://support.aurum-erp.com/api/errors', 
                    json=error_data, timeout=5)
    except:
        # Fallback to local logging
        app.logger.error(f"Error reporting failed: {error_data}")
```

#### 2. Health Monitoring
```python
# health_monitor.py
import psutil
import requests

def system_health_check():
    health_data = {
        'cpu_usage': psutil.cpu_percent(),
        'memory_usage': psutil.virtual_memory().percent,
        'disk_usage': psutil.disk_usage('/').percent,
        'application_status': 'running'
    }
    
    # Send to monitoring service
    requests.post('https://monitoring.aurum-erp.com/api/health',
                json=health_data)
```

### Escalation Procedures

#### 1. Priority Levels
- **P1 - Critical**: System down, data loss
- **P2 - High**: Major feature broken, security issue
- **P3 - Medium**: Performance issues, minor bugs
- **P4 - Low**: Cosmetic issues, enhancements

#### 2. Response Times
- **P1**: 1 hour response, 4 hour resolution
- **P2**: 4 hour response, 24 hour resolution
- **P3**: 24 hour response, 72 hour resolution
- **P4**: 72 hour response, 2 week resolution

---

## ✅ Support Checklist

### Initial Setup
- [ ] System requirements verified
- [ ] Database initialized
- [ ] Application deployed
- [ ] Health checks passing
- [ ] Backup procedures tested

### Ongoing Maintenance
- [ ] Daily health checks
- [ ] Weekly backup verification
- [ ] Monthly performance review
- [ ] Quarterly security updates
- [ ] Annual disaster recovery test

### Documentation Updates
- [ ] User manual current
- [ ] Technical docs updated
- [ ] Support procedures documented
- [ ] Contact information verified

---

## 🎯 Best Practices

### Development
- Use version control (Git)
- Implement automated testing
- Document code changes
- Follow security best practices

### Operations
- Monitor system performance
- Maintain regular backups
- Update dependencies regularly
- Plan for capacity growth

### Support
- Log all issues and resolutions
- Provide timely responses
- Follow escalation procedures
- Continuously improve processes

---

*This technical support guide provides comprehensive information for system administrators and support teams. For user documentation, refer to the USER_TRAINING_MANUAL.md*
