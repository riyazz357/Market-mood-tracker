import streamlit as st
import yfinance as yf
from bs4 import BeautifulSoup
import requests
import pandas as pd
from textblob import TextBlob
from datetime import datetime

# --- CONFIGURATION ---
st.set_page_config(page_title="Market Mood Tracker", layout="wide")

# --- FUNCTION 1: SCRAPE NEWS (The Data Miner) ---
def get_news(ticker):
    """
    Scrapes the FinViz website for the latest headlines about a stock.
    FinViz is great because it lists news in a simple table.
    """
    url = f"https://finviz.com/quote.ashx?t={ticker}&p=d"
    
    # We need 'headers' so FinViz doesn't block us
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
    
    try:
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Find the specific news table (ID usually 'news-table')
        news_table = soup.find(id='news-table')
        
        if not news_table:
            return []

        parsed_news = []
        
        # Iterate through rows in the table
        for row in news_table.findAll('tr'):
            # The headline is inside the 'a' tag
            title_tag = row.a
            if title_tag:
                text = title_tag.text
                parsed_news.append(text)
                
                # Limit to latest 10 headlines to keep it fast
                if len(parsed_news) >= 10:
                    break
                    
        return parsed_news

    except Exception as e:
        st.error(f"Could not fetch news: {e}")
        return []

# --- FUNCTION 2: ANALYZE SENTIMENT (The AI Brain) ---
def analyze_sentiment(headlines):
    """
    Uses TextBlob to determine if headlines are Positive or Negative.
    Returns: Average polarity score (-1 to 1).
    """
    total_score = 0
    count = 0
    
    if not headlines:
        return 0, pd.DataFrame() # Return 0 and empty DataFrame
    
    results = []
    
    for headline in headlines:
        analysis = TextBlob(headline)
        score = analysis.sentiment.polarity # -1 (Bad) to 1 (Good)
        total_score += score
        count += 1
        
        # Classify for display
        if score > 0.1: label = "🟢 Bullish"
        elif score < -0.1: label = "🔴 Bearish"
        else: label = "⚪ Neutral"
        
        results.append([headline, label, round(score, 2)])
        
    avg_score = total_score / count
    df = pd.DataFrame(results, columns=["Headline", "Sentiment", "Score"])
    return avg_score, df

# --- MAIN DASHBOARD ---
st.title("🧠 AI Market Mood Tracker")
st.markdown("Analyze stock price history vs. Media Sentiment.")

# Sidebar for Input
with st.sidebar:
    st.header("Search")
    ticker = st.text_input("Enter Stock Ticker", "AAPL").upper()
    st.markdown("Examples: AAPL, TSLA, NVDA, MSFT")

if ticker:
    # 1. GET STOCK DATA
    stock = yf.Ticker(ticker)
    
    # Check if stock exists by trying to fetch history
    hist = stock.history(period="1mo")
    
    if hist.empty:
        st.error("Invalid Ticker or No Data Found.")
    else:
        # Display Current Price
        current_price = hist['Close'].iloc[-1]
        st.metric(label=f"{ticker} Price", value=f"${current_price:.2f}")
        
        # 2. PLOT CHART
        st.subheader("📉 Price History (Last 30 Days)")
        st.line_chart(hist['Close'])
        
        # 3. ANALYZE NEWS
        st.subheader(f"📰 News Sentiment for {ticker}")
        
        with st.spinner('Scraping news and analyzing sentiment...'):
            headlines = get_news(ticker)
            avg_score, sentiment_df = analyze_sentiment(headlines)
        
        # Display Sentiment Meter
        col1, col2 = st.columns([1, 3])
        
        with col1:
            st.markdown("### Mood Score")
            if avg_score > 0.1:
                st.success(f"Market feels: POSITIVE (+{avg_score:.2f})")
            elif avg_score < -0.1:
                st.error(f"Market feels: NEGATIVE ({avg_score:.2f})")
            else:
                st.warning(f"Market feels: NEUTRAL ({avg_score:.2f})")
                
        with col2:
            st.markdown("### Latest Headlines Analysis")
            st.dataframe(sentiment_df, use_container_width=True)

else:
    st.info("Please enter a ticker symbol to begin.")