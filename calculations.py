from database import get_db_cursor, get_db_connection
from datetime import datetime, timedelta
import json

class CalculationEngine:
    """Core calculation engine for transaction-weighted averages and financial metrics."""
    
    @staticmethod
    def calculate_weighted_average_fx_rate(currency_id, start_date=None, end_date=None):
        """Calculate transaction-weighted average FX rate for a currency."""
        with get_db_cursor() as cursor:
            query = '''
                SELECT 
                    ct.amount,
                    ct.fx_rate
                FROM cash_transactions ct
                JOIN banks b ON ct.bank_id = b.id
                WHERE b.currency_id = ?
            '''
            params = [currency_id]
            
            if start_date:
                query += ' AND ct.transaction_date >= ?'
                params.append(start_date)
            if end_date:
                query += ' AND ct.transaction_date <= ?'
                params.append(end_date)
                
            cursor.execute(query, params)
            transactions = cursor.fetchall()
            
            if not transactions:
                return 1.0
                
            total_amount = sum(t['amount'] for t in transactions)
            if total_amount == 0:
                return 1.0
                
            weighted_sum = sum(t['amount'] * t['fx_rate'] for t in transactions)
            return weighted_sum / total_amount
    
    @staticmethod
    def calculate_cash_bank_positions():
        """Compute multi-currency cash & bank balances with weighted avg USD conversion."""
        with get_db_cursor() as cursor:
            cursor.execute('''
                SELECT 
                    b.name as account_name,
                    b.account_type,
                    c.code as currency_code,
                    c.symbol as currency_symbol,
                    SUM(CASE WHEN ct.transaction_type = 'inflow' THEN ct.amount ELSE 0 END) as total_inflow,
                    SUM(CASE WHEN ct.transaction_type = 'outflow' THEN ct.amount ELSE 0 END) as total_outflow,
                    COUNT(ct.id) as transaction_count
                FROM banks b
                JOIN currencies c ON b.currency_id = c.id
                LEFT JOIN cash_transactions ct ON b.id = ct.bank_id
                GROUP BY b.id, c.id
                ORDER BY b.name, c.code
            ''')
            
            positions = []
            for row in cursor.fetchall():
                net_balance = row['total_inflow'] - row['total_outflow']
                
                # Get weighted average rate for this currency
                cursor.execute('SELECT id FROM currencies WHERE code = ?', (row['currency_code'],))
                currency_row = cursor.fetchone()
                if currency_row:
                    w_avg_rate = CalculationEngine.calculate_weighted_average_fx_rate(currency_row['id'])
                else:
                    w_avg_rate = 1.0
                
                usd_value = net_balance * w_avg_rate
                
                positions.append({
                    'account': row['account_name'],
                    'account_type': row['account_type'],
                    'currency': row['currency_code'],
                    'symbol': row['currency_symbol'],
                    'balance': round(net_balance, 2),
                    'total_inflow': round(row['total_inflow'], 2),
                    'total_outflow': round(row['total_outflow'], 2),
                    'transaction_count': row['transaction_count'],
                    'weighted_avg_rate': round(w_avg_rate, 6),
                    'usd_value': round(usd_value, 2)
                })
            
            return positions
    
    @staticmethod
    def get_gold_inventory():
        """Get gold vault positions with current valuations."""
        with get_db_cursor() as cursor:
            cursor.execute('''
                SELECT 
                    v.location_code,
                    v.name as location_name,
                    v.address,
                    gi.quantity_kg,
                    gi.avg_acquisition_price,
                    gi.last_updated,
                    -- Calculate current market price (simplified - in real system this would come from market data)
                    (gi.avg_acquisition_price * 1.008) as current_market_price
                FROM gold_inventory gi
                JOIN vaults v ON gi.vault_id = v.id
                ORDER BY v.location_code
            ''')
            
            inventory = []
            for row in cursor.fetchall():
                current_price = row['current_market_price']
                usd_value = row['quantity_kg'] * current_price
                unrealized_pnl = usd_value - (row['quantity_kg'] * row['avg_acquisition_price'])
                
                inventory.append({
                    'location': row['location_name'],
                    'location_code': row['location_code'],
                    'address': row['address'],
                    'qty_kg': round(row['quantity_kg'], 3),
                    'avg_price_usd_kg': round(row['avg_acquisition_price'], 2),
                    'current_price_usd_kg': round(current_price, 2),
                    'usd_value': round(usd_value, 2),
                    'unrealized_pnl': round(unrealized_pnl, 2),
                    'last_updated': row['last_updated'] if isinstance(row['last_updated'], str) else row['last_updated'].strftime('%Y-%m-%d') if row['last_updated'] else None
                })
            
            return inventory
    
    @staticmethod
    def get_customer_gold_positions():
        """Get per-customer open gold positions with risk calculations."""
        with get_db_cursor() as cursor:
            cursor.execute('''
                SELECT 
                    c.name as customer_name,
                    c.contact_email,
                    c.credit_limit,
                    cgp.quantity_kg,
                    cgp.avg_price,
                    cgp.current_price,
                    cgp.stop_level,
                    cgp.last_updated
                FROM customers c
                JOIN customer_gold_positions cgp ON c.id = cgp.customer_id
                WHERE cgp.quantity_kg > 0
                ORDER BY cgp.quantity_kg DESC
            ''')
            
            positions = []
            for row in cursor.fetchall():
                qty_kg = row['quantity_kg']
                avg_price = row['avg_price']
                current_price = row['current_price']
                
                usd_value = qty_kg * current_price
                cost_basis = qty_kg * avg_price
                pnl = usd_value - cost_basis
                pnl_pct = (pnl / cost_basis) * 100 if cost_basis > 0 else 0
                
                # Risk calculations
                stop_level = row['stop_level']
                exposure_usd = abs(pnl)
                at_risk = current_price <= stop_level
                margin_call_pct = ((current_price - stop_level) / stop_level) * 100 if stop_level > 0 else 100
                
                positions.append({
                    'customer': row['customer_name'],
                    'contact_email': row['contact_email'],
                    'credit_limit': row['credit_limit'],
                    'qty_kg': round(qty_kg, 3),
                    'avg_price': round(avg_price, 2),
                    'current_price': round(current_price, 2),
                    'usd_value': round(usd_value, 2),
                    'cost_basis': round(cost_basis, 2),
                    'pnl': round(pnl, 2),
                    'pnl_pct': round(pnl_pct, 2),
                    'stop_level': round(stop_level, 2),
                    'exposure_usd': round(exposure_usd, 2),
                    'at_risk': at_risk,
                    'margin_call_pct': round(margin_call_pct, 2),
                    'last_updated': row['last_updated'] if isinstance(row['last_updated'], str) else row['last_updated'].strftime('%Y-%m-%d') if row['last_updated'] else None
                })
            
            return positions
    
    @staticmethod
    def get_foreign_accounts():
        """Get foreign counterparty balances with USD conversion."""
        with get_db_cursor() as cursor:
            cursor.execute('''
                SELECT 
                    fc.name as counterparty,
                    fc.counterparty_type,
                    c.code as currency_code,
                    c.symbol as currency_symbol,
                    fab.balance,
                    fab.weighted_avg_rate,
                    fab.last_updated
                FROM foreign_account_balances fab
                JOIN foreign_counterparties fc ON fab.counterparty_id = fc.id
                JOIN currencies c ON fc.currency_id = c.id
                ORDER BY fc.name
            ''')
            
            accounts = []
            for row in cursor.fetchall():
                usd_value = row['balance'] * row['weighted_avg_rate']
                
                accounts.append({
                    'counterparty': row['counterparty'],
                    'counterparty_type': row['counterparty_type'],
                    'currency': row['currency_code'],
                    'symbol': row['currency_symbol'],
                    'balance': round(row['balance'], 2),
                    'weighted_avg_rate': round(row['weighted_avg_rate'], 6),
                    'usd_value': round(usd_value, 2),
                    'last_updated': row['last_updated'] if isinstance(row['last_updated'], str) else row['last_updated'].strftime('%Y-%m-%d') if row['last_updated'] else None
                })
            
            return accounts
    
    @staticmethod
    def get_fx_rate_analysis():
        """Get FX rate analysis and trends."""
        with get_db_cursor() as cursor:
            cursor.execute('''
                SELECT 
                    c.code as currency_code,
                    c.symbol,
                    COUNT(ct.id) as transaction_count,
                    AVG(ct.fx_rate) as avg_rate,
                    MIN(ct.fx_rate) as min_rate,
                    MAX(ct.fx_rate) as max_rate,
                    SUM(ct.amount) as total_volume,
                    MIN(ct.transaction_date) as first_transaction,
                    MAX(ct.transaction_date) as last_transaction
                FROM currencies c
                LEFT JOIN banks b ON c.id = b.currency_id
                LEFT JOIN cash_transactions ct ON b.id = ct.bank_id
                WHERE ct.id IS NOT NULL
                GROUP BY c.id
                ORDER BY c.code
            ''')
            
            fx_analysis = []
            for row in cursor.fetchall():
                if row['transaction_count'] > 0:
                    volatility = ((row['max_rate'] - row['min_rate']) / row['avg_rate']) * 100 if row['avg_rate'] > 0 else 0
                    
                    fx_analysis.append({
                        'currency': row['currency_code'],
                        'symbol': row['symbol'],
                        'transaction_count': row['transaction_count'],
                        'avg_rate': round(row['avg_rate'], 6),
                        'min_rate': round(row['min_rate'], 6),
                        'max_rate': round(row['max_rate'], 6),
                        'volatility_pct': round(volatility, 2),
                        'total_volume': round(row['total_volume'], 2),
                        'first_transaction': row['first_transaction'],
                        'last_transaction': row['last_transaction']
                    })
            
            return fx_analysis
    
    @staticmethod
    def get_audit_log(limit=100):
        """Get recent audit log entries."""
        with get_db_cursor() as cursor:
            cursor.execute('''
                SELECT 
                    al.table_name,
                    al.record_id,
                    al.action,
                    al.old_values,
                    al.new_values,
                    al.user_id,
                    al.timestamp
                FROM audit_log al
                ORDER BY al.timestamp DESC
                LIMIT ?
            ''', (limit,))
            
            log_entries = []
            for row in cursor.fetchall():
                log_entries.append({
                    'table_name': row['table_name'],
                    'record_id': row['record_id'],
                    'action': row['action'],
                    'old_values': json.loads(row['old_values']) if row['old_values'] else None,
                    'new_values': json.loads(row['new_values']) if row['new_values'] else None,
                    'user_id': row['user_id'],
                    'timestamp': row['timestamp'].strftime('%Y-%m-%d %H:%M:%S') if not isinstance(row['timestamp'], str) else row['timestamp']
                })
            
            return log_entries
    
    @staticmethod
    def calculate_summary_metrics():
        """Calculate overall summary metrics for the dashboard."""
        cash_positions = CalculationEngine.calculate_cash_bank_positions()
        gold_inventory = CalculationEngine.get_gold_inventory()
        customer_positions = CalculationEngine.get_customer_gold_positions()
        foreign_accounts = CalculationEngine.get_foreign_accounts()
        
        total_cash_usd = sum(p['usd_value'] for p in cash_positions)
        total_gold_usd = sum(g['usd_value'] for g in gold_inventory)
        total_gold_kg = sum(g['qty_kg'] for g in gold_inventory)
        total_customer_usd = sum(c['usd_value'] for c in customer_positions)
        total_foreign_usd = sum(a['usd_value'] for a in foreign_accounts)
        total_exposure_usd = sum(c['exposure_usd'] for c in customer_positions)
        at_risk_count = sum(1 for c in customer_positions if c['at_risk'])
        total_assets_usd = total_cash_usd + total_gold_usd + total_foreign_usd
        
        return {
            'total_assets_usd': round(total_assets_usd, 2),
            'total_cash_usd': round(total_cash_usd, 2),
            'total_gold_usd': round(total_gold_usd, 2),
            'total_gold_kg': round(total_gold_kg, 3),
            'total_customer_usd': round(total_customer_usd, 2),
            'total_foreign_usd': round(total_foreign_usd, 2),
            'total_exposure_usd': round(total_exposure_usd, 2),
            'at_risk_count': at_risk_count,
            'total_customers': len(customer_positions),
            'total_vaults': len(gold_inventory),
            'total_banks': len(set(p['account'] for p in cash_positions))
        }
