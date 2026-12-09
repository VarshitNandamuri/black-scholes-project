# Black-Scholes Option Pricing with Real Market Comparison

## Overview

This project uses the Black-Scholes option pricing model to calculate theoretical option prices and compare them with real market prices from Yahoo Finance.

The goal of this project is to understand how mathematical models are used in financial markets and how factors such as stock price, volatility, and expiration dates affect option prices.

## Features

- Downloads real stock price data using Yahoo Finance.
- Calculates time to maturity using option expiration dates.
- Estimates historical volatility from daily stock returns.
- Calculates theoretical call and put option prices.
- Uses implied volatility when available.
- Compares theoretical call option prices with market prices.
- Displays the results in a comparison table.
- Generates a graph showing model prices and market prices.

## Technologies Used

- Python
- NumPy
- SciPy
- Matplotlib
- yfinance

## Installation and Setup

Make sure Python 3 and pip are installed on your computer.

Clone the repository:

```bash
git clone https://github.com/VarshitNandamuri/black-scholes-project.git
```

Navigate to the project folder:

```bash
cd black-scholes-project
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

## How to Run

Run the Python program:

```bash
python black_scholes.py
```

The program uses Apple (AAPL) stock by default. To analyze another stock, change the stock symbol in `black_scholes.py`.

An internet connection is required to download market data from Yahoo Finance.

## How It Works

1. Downloads one year of historical stock price data.
2. Calculates daily stock returns and annualized volatility.
3. Retrieves available option expiration dates.
4. Selects an expiration date and calculates the time to maturity.
5. Retrieves call option data from Yahoo Finance.
6. Selects strike prices near the current stock price.
7. Calculates theoretical option prices using the Black-Scholes model.
8. Compares the calculated prices with market prices.
9. Displays the results and generates a graph.

## Example Output

The program displays the following information in the terminal:

- Current stock price
- Available expiration dates
- Selected strike prices
- Implied volatility
- Theoretical option prices
- Market option prices
- Differences between theoretical and market prices

The program also generates a graph comparing Black-Scholes model prices with actual market prices.

The graph is saved as `AAPL_model_vs_market.png` when using the default stock symbol.

The results may change depending on current market conditions and available option data.

## Testing

The project can be tested manually by running the program and checking that:

- Stock price data is downloaded successfully.
- Available option expiration dates are displayed.
- The comparison table contains calculated and market prices.
- The graph is generated and saved successfully.
- The program displays a message if no option expirations are available.

## What I Learned

Through this project, I learned how to work with real financial data, apply mathematical models using Python, and visualize results using Matplotlib.

I also learned how volatility, strike prices, and expiration dates affect option pricing and why theoretical prices may differ from actual market prices.

## Future Improvements

- Retrieve dividend yields and interest rates from live data.
- Add option Greeks such as Delta and Gamma.
- Add automated tests.
- Improve error handling for unavailable market data.
- Build an interactive dashboard using Streamlit.

## Disclaimer

This project is intended for educational purposes only and should not be used to make financial or investment decisions.

## Author

Sai Varshit Nandamuri

Computer Science Student at the University of Maryland, Baltimore County (UMBC).
