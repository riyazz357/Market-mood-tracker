# 📈 Market Mood Tracker (Capstone Project)

A sophisticated financial dashboard that combines real-time stock data with AI-powered news sentiment analysis. It scrapes the latest headlines for a given company and calculates a "Mood Score" to determine if the market sentiment is Bullish (Positive) or Bearish (Negative).


## 🚀 Features

* **Live Stock Data:** Fetches up-to-the-minute price history using `yfinance`.
* **News Scraping:** Automatically mines financial headlines from **FinViz** (a popular stock market portal).
* **AI Analysis:** Uses Natural Language Processing (NLP) via `TextBlob` to read headlines and assign a sentiment score (-1 to +1).
* **Interactive Dashboard:** Built with **Streamlit** for a clean, browser-based UI.

## 🛠️ Tech Stack

* **Frontend:** `streamlit` (Web Dashboard)
* **Financial Data:** `yfinance` (Yahoo Finance API)
* **Scraper:** `BeautifulSoup` (HTML Parsing) & `requests`
* **AI/NLP:** `TextBlob` (Sentiment Analysis)
* **Data Processing:** `pandas`

## ⚙️ Installation

### 1. Install Dependencies
```bash
pip install streamlit yfinance beautifulsoup4 textblob requests pandas