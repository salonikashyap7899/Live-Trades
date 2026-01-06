# 🎯 Risk Manager Pro - Binance Futures Trading Bot

## 📖 Overview
Professional risk management system for Binance Futures trading with automatic position sizing, leverage calculation, and TP/SL management.

## ✨ Features

### Core Features
- ✅ **Automatic Position Sizing** - Risk 1% per trade with custom formula
- ✅ **Smart Leverage Calculation** - Based on SL distance: `100 / (SL% + 0.2)`
- ✅ **Multi-Level Take Profit** - TP1 (partial exit) + TP2 (full exit)
- ✅ **Automatic Stop Loss** - Guaranteed execution on Binance
- ✅ **Live Price Updates** - Real-time market data every 2 seconds
- ✅ **Trade History Log** - Persistent session-based logging
- ✅ **Daily Trade Limits** - Maximum 4 trades per day
- ✅ **TradingView Integration** - Live charts for all symbols

### Risk Management
- 1% capital risk per trade
- Custom position sizing formula: `[Risk ÷ (SL% + 0.2)] × 100`
- Support for both ISOLATED and CROSS margin modes
- Leverage up to 125x (automatically calculated)

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- Binance Futures account with API keys
- Funded Binance Futures wallet

### Installation

1. **Install Dependencies**
```bash
cd /app/backend
pip install -r requirements.txt
```

2. **Configure API Keys**
Edit `config.py`:
```python
BINANCE_KEY = 'your_api_key_here'
BINANCE_SECRET = 'your_secret_key_here'
```

3. **Run the Application**
```bash
python app.py
```

Access at: `http://localhost:8001`

## 📊 Usage Guide

### Placing a Trade

1. **Select Symbol** - Choose from all Binance Futures USDT pairs
2. **Choose Side** - LONG or SHORT
3. **Set Entry** - Auto-fills with market price or manual entry
4. **Define Stop Loss** (Mandatory)
   - SL % Movement: Percentage from entry
   - SL Points: Absolute price level
5. **Set Take Profits** (Optional)
   - TP1: Price + Percentage to close
   - TP2: Final exit price
6. **Review Suggestions**
   - Suggested Position Size (units)
   - Suggested Leverage (calculated)
7. **Execute** - Click "EXECUTE EXCHANGE ORDER"

### Example Trade

**Scenario:** BTC at $95,000, 2% SL, $10,000 balance

**Inputs:**
- Symbol: BTCUSDT
- Side: LONG
- Entry: 95000
- SL Type: SL % Movement
- SL Value: 2
- TP1: 96000 (50% exit)
- TP2: 97000 (remaining 50%)

**Calculated:**
- Risk: $100 (1% of $10,000)
- Leverage: 45x `[100 / (2 + 0.2)]`
- Position Size: 0.047 BTC
- SL Price: $93,100

**Orders Placed:**
1. Market Buy: 0.047 BTC @ 95000
2. Stop Loss: Sell 0.047 BTC if price hits 93100
3. TP1: Sell 0.0235 BTC at 96000
4. TP2: Sell 0.0235 BTC at 97000

## 🔧 Configuration

### config.py
```python
# API Credentials
BINANCE_KEY = 'your_key'
BINANCE_SECRET = 'your_secret'

# Risk Management
DAILY_MAX_TRADES = 4
DAILY_MAX_PER_SYMBOL = 2
RISK_PERCENT = 1.0
TOTAL_CAPITAL_DEFAULT = 10000.0
```

### app.py
```python
# Session Configuration
app.config['SESSION_TYPE'] = 'filesystem'
app.config['SESSION_FILE_DIR'] = '/tmp/flask_session'

# Server Configuration
app.run(host='0.0.0.0', port=8001, debug=True)
```

## 📁 Project Structure

```
/app/backend/
├── app.py              # Main Flask application
├── logic.py            # Trading logic and Binance API
├── config.py           # Configuration and API keys
├── requirements.txt    # Python dependencies
├── templates/
│   └── index.html      # Main UI template
├── static/
│   └── style.css       # Styling
└── FIXES_APPLIED.md    # Documentation of fixes
```

## 🎨 UI Components

### Left Panel - Core Controls
- Symbol selector
- LONG/SHORT toggle
- Order type (MARKET/LIMIT)
- Margin mode (ISOLATED/CROSS)
- Entry price input
- TP1, TP2 configuration
- SL configuration
- Position/Leverage overrides
- Execute button

### Right Panel
- TradingView live chart
- Live trade log (recent trades first)
- Trade details: Entry, SL, TP1, TP2, Leverage

## 🔍 API Endpoints

### GET `/`
Main trading interface

### GET `/get_live_price/<symbol>`
Returns live price for specified symbol
```json
{"price": 95000.50}
```

### POST `/`
Place trade order (form submission)

## 📈 Position Sizing Formula

```
Risk Amount = Unutilized Capital × 1%
SL Percentage = (SL Distance / Entry) × 100
Max Leverage = 100 / (SL% + 0.2)
Position Value = [Risk ÷ (SL% + 0.2)] × 100
Position Size = Position Value / Entry Price
```

## 🛡️ Safety Features

1. **Mandatory Stop Loss** - Cannot place trade without SL
2. **Daily Trade Limit** - Maximum 4 trades per day
3. **Automatic Leverage** - Calculated based on risk
4. **Position Size Validation** - Respects Binance min/max
5. **Price/Quantity Rounding** - Matches exchange filters

## 🐛 Troubleshooting

### Issue: Orders not executing
**Solution:** Check Binance logs
```bash
tail -f /var/log/supervisor/backend.err.log
```

### Issue: Live logs not updating
**Solution:** Clear session directory
```bash
rm -rf /tmp/flask_session/*
```

### Issue: API connection error
**Solution:** Verify API keys and permissions
- Enable Futures trading
- Enable "Enable Futures" permission
- Whitelist IP if restricted

### Issue: Insufficient balance
**Solution:** Transfer funds to Futures wallet
- Go to Binance > Wallet > Futures
- Transfer from Spot to Futures

## 📝 Order Types Explained

### STOP Order
- Triggers when market reaches `stopPrice`
- Executes at `price` (limit price)
- `timeInForce="GTC"` - Good Till Cancelled
- Used for Stop Loss

### TAKE_PROFIT Order
- Triggers when market reaches `stopPrice`
- Executes at `price` (limit price)
- Can specify `quantity` or `closePosition="true"`
- Used for Take Profit levels

## 🔐 Security Best Practices

1. **Never commit config.py** - Add to .gitignore
2. **Use API key restrictions** - Restrict to IP if possible
3. **Enable only required permissions** - Futures trading only
4. **Use separate keys for testing** - Testnet keys for development
5. **Monitor daily limits** - 4 trades max prevents excessive losses

## 📊 Example Logs

```
✅ LONG BTCUSDT (0.001)
Ent: 95000.00 | SL: 93100.00 | TP1: 96000.00 | TP2: 97000.00 | Lev: 45x
```

## 🌐 Deployment

### Production Deployment
Replace Flask dev server with Gunicorn:

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8001 app:app
```

### Environment Variables
```bash
export BINANCE_KEY='your_key'
export BINANCE_SECRET='your_secret'
```

## 📞 Support

For issues or questions:
1. Check `FIXES_APPLIED.md` for recent updates
2. Review Binance API docs
3. Check application logs

## ⚖️ Disclaimer

**USE AT YOUR OWN RISK**

This is a trading bot that executes real trades with real money on Binance Futures. 

- Futures trading involves high risk
- Past performance does not guarantee future results
- Only trade with money you can afford to lose
- Test thoroughly with small positions first
- The developers are not responsible for trading losses

## 📜 License

Private use only. Not for redistribution.

---

**Version:** 2.0  
**Last Updated:** January 2026  
**Status:** Production Ready ✅
# Live-Trades
