from flask import Flask, render_template, jsonify, request
from datetime import datetime, timedelta
import json
import os
from database import init_database, seed_initial_data, generate_sample_transactions
from calculations import CalculationEngine

app = Flask(__name__)

# Initialize database on startup
if not os.path.exists('precious_metals_erp.db'):
    init_database()
    seed_initial_data()
    generate_sample_transactions()

# ─── API Routes ────────────────────────────────────────────────────────────────

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/dashboard')
def dashboard():
    """Main dashboard API endpoint with all financial data."""
    try:
        # Get all data using the calculation engine
        cash_positions = CalculationEngine.calculate_cash_bank_positions()
        gold_inventory = CalculationEngine.get_gold_inventory()
        customer_gold = CalculationEngine.get_customer_gold_positions()
        foreign_accounts = CalculationEngine.get_foreign_accounts()
        summary = CalculationEngine.calculate_summary_metrics()

        return jsonify({
            'meta': {
                'refreshed_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'next_refresh': (datetime.now() + timedelta(hours=2)).strftime('%H:%M'),
                'data_source': 'SQLite Database',
                'calculation_method': 'Transaction-Weighted Average'
            },
            'summary': summary,
            'cash_positions': cash_positions,
            'gold_inventory': gold_inventory,
            'customer_gold': customer_gold,
            'foreign_accounts': foreign_accounts,
        })
    except Exception as e:
        app.logger.error(f"Dashboard API error: {str(e)}")
        return jsonify({'error': 'Failed to load dashboard data'}), 500

# ─── Additional API Routes ────────────────────────────────────────────────────────

@app.route('/api/cash-positions')
def api_cash_positions():
    """Detailed cash and bank positions API."""
    try:
        positions = CalculationEngine.calculate_cash_bank_positions()
        return jsonify({
            'positions': positions,
            'total_usd': sum(p['usd_value'] for p in positions),
            'total_transactions': sum(p['transaction_count'] for p in positions)
        })
    except Exception as e:
        app.logger.error(f"Cash positions API error: {str(e)}")
        return jsonify({'error': 'Failed to load cash positions'}), 500

@app.route('/api/foreign-accounts')
def api_foreign_accounts():
    """Foreign accounts API."""
    try:
        accounts = CalculationEngine.get_foreign_accounts()
        return jsonify({
            'accounts': accounts,
            'total_usd': sum(a['usd_value'] for a in accounts)
        })
    except Exception as e:
        app.logger.error(f"Foreign accounts API error: {str(e)}")
        return jsonify({'error': 'Failed to load foreign accounts'}), 500

@app.route('/api/gold-inventory')
def api_gold_inventory():
    """Gold inventory API."""
    try:
        inventory = CalculationEngine.get_gold_inventory()
        return jsonify({
            'inventory': inventory,
            'total_kg': sum(g['qty_kg'] for g in inventory),
            'total_usd': sum(g['usd_value'] for g in inventory)
        })
    except Exception as e:
        app.logger.error(f"Gold inventory API error: {str(e)}")
        return jsonify({'error': 'Failed to load gold inventory'}), 500

@app.route('/api/customer-positions')
def api_customer_positions():
    """Customer positions API."""
    try:
        positions = CalculationEngine.get_customer_gold_positions()
        return jsonify({
            'positions': positions,
            'total_usd': sum(c['usd_value'] for c in positions),
            'at_risk_count': sum(1 for c in positions if c['at_risk'])
        })
    except Exception as e:
        app.logger.error(f"Customer positions API error: {str(e)}")
        return jsonify({'error': 'Failed to load customer positions'}), 500

@app.route('/api/fx-analysis')
def api_fx_analysis():
    """FX rate analysis API."""
    try:
        analysis = CalculationEngine.get_fx_rate_analysis()
        return jsonify({'fx_analysis': analysis})
    except Exception as e:
        app.logger.error(f"FX analysis API error: {str(e)}")
        return jsonify({'error': 'Failed to load FX analysis'}), 500

@app.route('/api/audit-log')
def api_audit_log():
    """Audit log API."""
    try:
        limit = request.args.get('limit', 100, type=int)
        log = CalculationEngine.get_audit_log(limit)
        return jsonify({'audit_log': log})
    except Exception as e:
        app.logger.error(f"Audit log API error: {str(e)}")
        return jsonify({'error': 'Failed to load audit log'}), 500

@app.route('/api/health')
def health_check():
    """Health check endpoint."""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'database': 'connected' if os.path.exists('precious_metals_erp.db') else 'missing'
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000, host='0.0.0.0')
