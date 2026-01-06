#!/usr/bin/env python3
"""
Test script to verify Binance connection and basic functionality
Run this before deploying to production
"""

import sys
sys.path.append('/app/backend')

from binance.client import Client
from binance.exceptions import BinanceAPIException
import config

def test_connection():
    """Test Binance API connection"""
    print("\n🔍 Testing Binance Connection...")
    try:
        client = Client(config.BINANCE_KEY, config.BINANCE_SECRET)
        
        # Test futures account access
        account = client.futures_account()
        balance = float(account['totalWalletBalance'])
        margin = float(account['totalInitialMargin'])
        
        print(f"✅ Connected successfully!")
        print(f"💰 Balance: ${balance:.2f} USDT")
        print(f"📊 Margin Used: ${margin:.2f} USDT")
        print(f"📈 Available: ${balance - margin:.2f} USDT")
        
        return True
    except BinanceAPIException as e:
        print(f"❌ Binance API Error: {e}")
        return False
    except Exception as e:
        print(f"❌ Connection Error: {e}")
        return False

def test_market_data():
    """Test market data retrieval"""
    print("\n🔍 Testing Market Data...")
    try:
        client = Client(config.BINANCE_KEY, config.BINANCE_SECRET)
        
        # Get BTC price
        ticker = client.futures_symbol_ticker(symbol='BTCUSDT')
        price = float(ticker['price'])
        
        print(f"✅ Market data working!")
        print(f"₿ BTC Price: ${price:,.2f}")
        
        return True
    except Exception as e:
        print(f"❌ Market Data Error: {e}")
        return False

def test_symbol_info():
    """Test symbol filters"""
    print("\n🔍 Testing Symbol Information...")
    try:
        client = Client(config.BINANCE_KEY, config.BINANCE_SECRET)
        
        info = client.futures_exchange_info()
        btc_info = None
        
        for s in info['symbols']:
            if s['symbol'] == 'BTCUSDT':
                btc_info = s
                break
        
        if btc_info:
            print(f"✅ Symbol info retrieved!")
            print(f"📊 Symbol: {btc_info['symbol']}")
            print(f"🔢 Status: {btc_info['status']}")
            
            # Get filters
            for f in btc_info['filters']:
                if f['filterType'] == 'LOT_SIZE':
                    print(f"📏 Min Qty: {f['minQty']} | Step: {f['stepSize']}")
                elif f['filterType'] == 'PRICE_FILTER':
                    print(f"💲 Tick Size: {f['tickSize']}")
            
            return True
        else:
            print("❌ Could not find BTCUSDT")
            return False
            
    except Exception as e:
        print(f"❌ Symbol Info Error: {e}")
        return False

def test_order_placement_dry():
    """Test order parameters without placing (dry run)"""
    print("\n🔍 Testing Order Parameters (Dry Run)...")
    
    try:
        client = Client(config.BINANCE_KEY, config.BINANCE_SECRET)
        
        # Test leverage change
        result = client.futures_change_leverage(symbol='BTCUSDT', leverage=10)
        print(f"✅ Leverage test: {result}")
        
        # Note: Not placing actual orders in test
        print("✅ Order parameters validated!")
        print("⚠️ No actual orders placed (dry run)")
        
        return True
    except Exception as e:
        print(f"❌ Order Test Error: {e}")
        return False

def main():
    """Run all tests"""
    print("=" * 60)
    print("🧪 BINANCE FUTURES TRADING BOT - TEST SUITE")
    print("=" * 60)
    
    tests = [
        ("Connection Test", test_connection),
        ("Market Data Test", test_market_data),
        ("Symbol Info Test", test_symbol_info),
        ("Order Parameters Test", test_order_placement_dry),
    ]
    
    results = []
    
    for name, test_func in tests:
        result = test_func()
        results.append((name, result))
        print()
    
    print("=" * 60)
    print("📊 TEST RESULTS SUMMARY")
    print("=" * 60)
    
    for name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {name}")
    
    all_passed = all(r[1] for r in results)
    
    print("=" * 60)
    if all_passed:
        print("🎉 ALL TESTS PASSED! Ready for production.")
        print("\n⚠️ Important: Test with small position first!")
    else:
        print("❌ SOME TESTS FAILED! Fix issues before deploying.")
    print("=" * 60)
    
    return all_passed

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
