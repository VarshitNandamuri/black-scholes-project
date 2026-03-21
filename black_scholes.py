import numpy as np
from scipy.stats import norm
import yfinance as yf
from datetime import datetime
import matplotlib.pyplot as plt

def black_scholes_call(S, K, T, r, sigma, q=0.0):
    d1 = (np.log(S / K) + (r - q + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    return S * np.exp(-q * T) * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)

def black_scholes_put(S, K, T, r, sigma, q=0.0):
    d1 = (np.log(S / K) + (r - q + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    return K * np.exp(-r * T) * norm.cdf(-d2) - S * np.exp(-q * T) * norm.cdf(-d1)

# get real stock data
stock_symbol = "AAPL"
ticker = yf.Ticker(stock_symbol)
hist = ticker.history(period="1y")

# current stock price
S = hist["Close"].iloc[-1]

# calculate daily log returns
returns = np.log(hist["Close"] / hist["Close"].shift(1)).dropna()

# annualized volatility
sigma = returns.std() * np.sqrt(252)


expirations = ticker.options
print(expirations)
if len(expirations) == 0:
    print("No option expirations available for this stock.")
    exit()

print("Available expirations:", expirations)

if len(expirations) > 3:
    expiry = expirations[3]
else:
    expiry = expirations[-1]

# option inputs
expiry_date = datetime.strptime(expiry, "%Y-%m-%d")
today = datetime.today()
days_to_expiry = (expiry_date - today).days
T = days_to_expiry / 365
r = 0.04
chain = ticker.option_chain(expiry)
calls = chain.calls
q = 0.005

chain = ticker.option_chain(expiry)
calls = chain.calls

closest_calls = calls.iloc[(calls['strike'] - S).abs().argsort()[:10]]
test_strikes = sorted(set(closest_calls['strike']))[:5]

print("Current Stock Price:", round(S, 4))
print("Auto-selected Strikes:", test_strikes)

model_prices = []
market_prices = []
actual_strikes = []

print("\nComparison Table")
print("K\tModel\tMarket\tDifference")

for K in test_strikes:
    closest = calls.iloc[(calls['strike'] - K).abs().argsort()[:1]]

    market_strike = closest['strike'].values[0]

    bid = closest['bid'].values[0]
    ask = closest['ask'].values[0]

    if bid == 0 or ask == 0:
        market_price = closest['lastPrice'].values[0]
    else:
        market_price = (bid + ask) / 2

    option_iv = closest['impliedVolatility'].values[0]

    if option_iv <= 0 or np.isnan(option_iv):
        option_iv = sigma

    call_price = black_scholes_call(S, market_strike, T, r, option_iv,q)

    difference = call_price - market_price

    model_prices.append(call_price)
    market_prices.append(market_price)
    actual_strikes.append(market_strike)

    print(f"{market_strike}\t{round(option_iv,4)}\t{round(call_price,4)}\t{round(market_price,4)}\t{round(difference,4)}")
    
    
combined = sorted(zip(actual_strikes, model_prices, market_prices))
actual_strikes, model_prices, market_prices = zip(*combined)

plt.figure(figsize=(8, 5))
plt.plot(actual_strikes, model_prices, marker='o', label='Black-Scholes Model')
plt.plot(actual_strikes, market_prices, marker='o', label='Market Price')

plt.xlabel("Strike Price")
plt.ylabel("Call Option Price")
plt.title(f"{stock_symbol} Call Prices: Model vs Market ({expiry})")
plt.legend()
plt.grid(True)
plt.savefig(f"{stock_symbol}_model_vs_market.png", dpi=300, bbox_inches="tight")
plt.show()
