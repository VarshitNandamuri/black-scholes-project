# Black-Scholes Option Pricing with Real Market Comparison

## Overview
This project implements the Black-Scholes option pricing model in Python and compares theoretical call option prices with real market option prices from Yahoo Finance.

## Features
- Downloads real stock price data using `yfinance`
- Calculates time to maturity from real expiration dates
- Estimates historical volatility from stock returns
- Uses option chain data for nearby strikes
- Compares Black-Scholes prices with market prices
- Plots model vs market prices across strikes

## Tools Used
- Python
- NumPy
- SciPy
- Matplotlib
- yfinance

## How It Works
1. Pulls 1 year of stock price history
2. Computes annualized volatility
3. Gets available option expirations
4. Selects a real expiration date
5. Pulls the call option chain
6. Chooses strikes near the current stock price
7. Computes theoretical Black-Scholes prices
8. Compares them with market prices
9. Plots the results

## Example Output
- Comparison table of strike, model price, market price, and difference
- Line chart showing Black-Scholes vs market option prices

## Future Improvements
- Use implied volatility instead of historical volatility
- Add dividend yield from live data
- Add Greeks such as Delta and Gamma
- Build a simple dashboard using Streamlit

## Author
Sai Varshit Nandamuri