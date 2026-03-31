import sqlite3
import os
from datetime import datetime, timedelta
from contextlib import contextmanager
import random

DATABASE_PATH = 'precious_metals_erp.db'

def get_db_connection():
    """Get database connection with row factory for dict-like access."""
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

@contextmanager
def get_db_cursor():
    """Context manager for database operations."""
    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        yield cursor
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

def init_database():
    """Initialize all database tables with proper schema."""
    with get_db_cursor() as cursor:
        # Currencies table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS currencies (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                code TEXT UNIQUE NOT NULL,
                name TEXT NOT NULL,
                symbol TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')

        # Banks and cash accounts
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS banks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                account_type TEXT NOT NULL CHECK (account_type IN ('Cash', 'Bank')),
                currency_id INTEGER NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (currency_id) REFERENCES currencies (id)
            )
        ''')

        # Cash transactions
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS cash_transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                transaction_id TEXT UNIQUE NOT NULL,
                bank_id INTEGER NOT NULL,
                transaction_date DATE NOT NULL,
                amount DECIMAL(15,2) NOT NULL,
                fx_rate DECIMAL(10,6) NOT NULL,
                transaction_type TEXT NOT NULL CHECK (transaction_type IN ('inflow', 'outflow')),
                description TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (bank_id) REFERENCES banks (id)
            )
        ''')

        # Vault locations
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS vaults (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                location_code TEXT UNIQUE NOT NULL,
                name TEXT NOT NULL,
                address TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')

        # Gold inventory
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS gold_inventory (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                vault_id INTEGER NOT NULL,
                quantity_kg DECIMAL(10,3) NOT NULL,
                avg_acquisition_price DECIMAL(10,2) NOT NULL,
                last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (vault_id) REFERENCES vaults (id)
            )
        ''')

        # Gold transactions
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS gold_transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                transaction_id TEXT UNIQUE NOT NULL,
                vault_id INTEGER NOT NULL,
                transaction_date DATE NOT NULL,
                quantity_kg DECIMAL(10,3) NOT NULL,
                price_usd_per_kg DECIMAL(10,2) NOT NULL,
                transaction_type TEXT NOT NULL CHECK (transaction_type IN ('buy', 'sell')),
                counterparty TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (vault_id) REFERENCES vaults (id)
            )
        ''')

        # Foreign counterparties
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS foreign_counterparties (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                currency_id INTEGER NOT NULL,
                counterparty_type TEXT NOT NULL CHECK (counterparty_type IN ('Gold Buyer', 'Partner', 'Supplier')),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (currency_id) REFERENCES currencies (id)
            )
        ''')

        # Foreign account balances
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS foreign_account_balances (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                counterparty_id INTEGER NOT NULL,
                balance DECIMAL(15,2) NOT NULL,
                weighted_avg_rate DECIMAL(10,6) NOT NULL,
                last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (counterparty_id) REFERENCES foreign_counterparties (id)
            )
        ''')

        # Customers
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS customers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE NOT NULL,
                contact_email TEXT,
                contact_phone TEXT,
                credit_limit DECIMAL(15,2),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')

        # Customer gold positions
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS customer_gold_positions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_id INTEGER NOT NULL,
                quantity_kg DECIMAL(10,3) NOT NULL,
                avg_price DECIMAL(10,2) NOT NULL,
                current_price DECIMAL(10,2) NOT NULL,
                stop_level DECIMAL(10,2) NOT NULL,
                last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (customer_id) REFERENCES customers (id)
            )
        ''')

        # Customer transactions
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS customer_transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                transaction_id TEXT UNIQUE NOT NULL,
                customer_id INTEGER NOT NULL,
                transaction_date DATE NOT NULL,
                quantity_kg DECIMAL(10,3) NOT NULL,
                price_usd_per_kg DECIMAL(10,2) NOT NULL,
                transaction_type TEXT NOT NULL CHECK (transaction_type IN ('buy', 'sell')),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (customer_id) REFERENCES customers (id)
            )
        ''')

        # Audit log
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS audit_log (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                table_name TEXT NOT NULL,
                record_id INTEGER NOT NULL,
                action TEXT NOT NULL CHECK (action IN ('INSERT', 'UPDATE', 'DELETE')),
                old_values TEXT,
                new_values TEXT,
                user_id TEXT,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')

        # System settings
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS system_settings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                setting_key TEXT UNIQUE NOT NULL,
                setting_value TEXT NOT NULL,
                description TEXT,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')

def seed_initial_data():
    """Seed database with initial realistic data."""
    with get_db_cursor() as cursor:
        # Insert currencies
        currencies = [
            ('USD', 'US Dollar', '$'),
            ('AED', 'UAE Dirham', 'د.إ'),
            ('EUR', 'Euro', '€'),
            ('GBP', 'British Pound', '£'),
            ('CHF', 'Swiss Franc', 'Fr')
        ]
        cursor.executemany('INSERT OR IGNORE INTO currencies (code, name, symbol) VALUES (?, ?, ?)', currencies)

        # Insert banks
        banks = [
            ('Cash', 'Cash', 1), ('Bank - Emirates NBD', 'Bank', 2), ('Bank - ADCB', 'Bank', 2), ('Bank - RAK Bank', 'Bank', 2),
            ('Cash', 'Cash', 1), ('Bank - HSBC', 'Bank', 1), ('Bank - Barclays', 'Bank', 4), ('Bank - UBS', 'Bank', 5)
        ]
        cursor.executemany('INSERT OR IGNORE INTO banks (name, account_type, currency_id) VALUES (?, ?, ?)', banks)

        # Insert vaults
        vaults = [
            ('KS', 'Vault KS', 'Dubai - Karama Storage'),
            ('MH', 'Vault MH', 'Dubai - Marina House'),
            ('MTMO', 'Vault MTMO', 'Dubai - Metals Trading Market')
        ]
        cursor.executemany('INSERT OR IGNORE INTO vaults (location_code, name, address) VALUES (?, ?, ?)', vaults)

        # Insert foreign counterparties
        counterparties = [
            ('Swiss Gold AG', 5, 'Gold Buyer'),
            ('London Bullion Co.', 4, 'Partner'),
            ('Frankfurt Metals GmbH', 3, 'Gold Buyer'),
            ('Dubai Gold Council', 2, 'Partner')
        ]
        cursor.executemany('INSERT OR IGNORE INTO foreign_counterparties (name, currency_id, counterparty_type) VALUES (?, ?, ?)', counterparties)

        # Insert customers
        customers = [
            ('Al Rashid Trading', 'info@alrashid.ae', '+971-4-1234567', 5000000),
            ('Gulf Metals DMCC', 'trading@gulfmetals.com', '+971-4-2345678', 10000000),
            ('Emirates Gold LLC', 'operations@emiratesgold.ae', '+971-4-3456789', 7500000),
            ('Horizon Commodities', 'info@horizoncommodities.com', '+971-4-4567890', 8000000),
            ('Desert Rose Jewellers', 'sales@desertrose.ae', '+971-4-5678901', 3000000),
            ('Nile Valley Exports', 'export@nilevalley.com', '+971-4-6789012', 6000000)
        ]
        cursor.executemany('INSERT OR IGNORE INTO customers (name, contact_email, contact_phone, credit_limit) VALUES (?, ?, ?, ?)', customers)

def generate_sample_transactions():
    """Generate sample transactions for testing."""
    with get_db_cursor() as cursor:
        # Generate cash transactions
        base_date = datetime.now() - timedelta(days=90)
        for i in range(120):
            date = base_date + timedelta(days=random.randint(0, 90))
            currency_id = random.randint(1, 5)
            bank_id = random.randint(1, 8)
            fx_rates = {1: 1.0, 2: 0.2723, 3: 1.085, 4: 1.27, 5: 1.115}
            
            cursor.execute('''
                INSERT OR IGNORE INTO cash_transactions 
                (transaction_id, bank_id, transaction_date, amount, fx_rate, transaction_type, description)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (
                f'TXN{1000+i}',
                bank_id,
                date.strftime('%Y-%m-%d'),
                round(random.uniform(10000, 500000), 2),
                fx_rates[currency_id] * random.uniform(0.98, 1.02),
                random.choice(['inflow', 'outflow']),
                f'Sample transaction {i+1}'
            ))

        # Generate gold inventory
        gold_data = [
            (1, 142.5, 61200),  # KS
            (2, 87.3, 60850),   # MH
            (3, 214.8, 61400)   # MTMO
        ]
        cursor.executemany('''
            INSERT OR IGNORE INTO gold_inventory (vault_id, quantity_kg, avg_acquisition_price)
            VALUES (?, ?, ?)
        ''', gold_data)

        # Generate customer positions
        customer_positions = [
            (1, 45.2, 60400, 61800),  # Al Rashid Trading
            (2, 120.0, 59900, 61800), # Gulf Metals DMCC
            (3, 33.7, 62100, 61800),  # Emirates Gold LLC
            (4, 78.5, 60700, 61800), # Horizon Commodities
            (5, 18.9, 61500, 61800),  # Desert Rose Jewellers
            (6, 55.0, 60200, 61800)  # Nile Valley Exports
        ]
        
        for customer_id, qty_kg, avg_price, current_price in customer_positions:
            stop_level = avg_price * 0.80  # 20% stop
            cursor.execute('''
                INSERT OR IGNORE INTO customer_gold_positions 
                (customer_id, quantity_kg, avg_price, current_price, stop_level)
                VALUES (?, ?, ?, ?, ?)
            ''', (customer_id, qty_kg, avg_price, current_price, stop_level))

        # Generate foreign account balances
        foreign_balances = [
            (1, 1850000, 1.112),  # Swiss Gold AG
            (2, 2300000, 1.268),  # London Bullion Co.
            (3, 900000, 1.083),   # Frankfurt Metals GmbH
            (4, 12500000, 0.2723) # Dubai Gold Council
        ]
        cursor.executemany('''
            INSERT OR IGNORE INTO foreign_account_balances (counterparty_id, balance, weighted_avg_rate)
            VALUES (?, ?, ?)
        ''', foreign_balances)

if __name__ == '__main__':
    if not os.path.exists(DATABASE_PATH):
        init_database()
        seed_initial_data()
        generate_sample_transactions()
        print("Database initialized successfully!")
    else:
        print("Database already exists.")
