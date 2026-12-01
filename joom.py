# ============================================
# WORLD MONITOR V1 - FINAL BUG FIXED VERSION
# Sabse Pahla Wala Code - Sab Bug Fix
# ============================================

import streamlit as st
import yfinance as yf
import feedparser
import urllib.parse
import datetime

# Page Setting
st.set_page_config(page_title="INFOME", page_icon="🌍", layout="wide")

# Header
st.title("🌍 WORLD MONITOR - WELLCOME TO INFOME ")
st.write(f"Hello BRO! TODAY: {datetime.datetime.now().strftime('%d %B %Y, %I:%M %p')}")
st.write("Gold | Stock Market | CSIR Invention | WORLD Ki News | Startup - WHAT DO YOU KNOW")
st.divider()

# ========== BUG FIX 1: NEWS FUNCTION ==========
def get_news(query, max_news=5):
    try:
        # FIX: Space ko encode kiya, ab error nahi aayega
        safe_query = urllib.parse.quote_plus(query)
        url = f"https://news.google.com/rss/search?q={safe_query}&hl=en-IN&gl=IN&ceid=IN:en"
        feed = feedparser.parse(url)
        result = []
        for entry in feed.entries[:max_news]:
            # Date ka bhi bug fix - agar date na ho to crash nahi hoga
            date_str = ""
            if hasattr(entry, 'published'):
                date_str = entry.published[:16]
            result.append({
                "title": entry.title,
                "link": entry.link,
                "date": date_str
            })
        return result
    except Exception as e:
        return []

def show_news_box(title, query):
    st.subheader(title)
    news = get_news(query)
    if len(news) == 0:
        st.write("NOT A NEW NEWZ. Plz... Refresh .")
    else:
        for n in news:
            st.write(f"✅ **{n['title']}**")
            st.write(f"   📅 {n['date']} | [LEARN MORE]({n['link']})")
            st.write("---")

# ========== BUG FIX 2: PRICE FUNCTION ==========
def get_price(code):
    try:
        ticker = yf.Ticker(code)
        # FIX: 2d ki jagah 5d kiya, taaki chutti wale din bhi data mile
        data = ticker.history(period="5d")
        if len(data) >= 2:
            price = float(data['Close'].iloc[-1])
            prev = float(data['Close'].iloc[-2])
            change = ((price - prev) / prev) * 100
            return price, change
        return None, None
    except:
        return None, None

# ========== SECTION 1: PAISA ==========
st.header("💰 1. Paisa - Gold, Stock Market, Crypto")

symbols = {
    "GOLD (World)": "GC=F",
    "SILVER": "SI=F",
    "SENSEX (India)": "^BSESN",
    "NIFTY 50 (India)": "^NSEI",
    "NASDAQ (USA)": "^IXIC",
    "DOW JONES (USA)": "^DJI",
    "Dollar vs Rupee": "USDINR=X",
    "BITCOIN": "BTC-USD",
}

cols = st.columns(4)
i = 0
for name, code in symbols.items():
    price, change = get_price(code)
    with cols[i % 4]:
        if price is not None:
            emoji = "🟢" if change >= 0 else "🔴"
            st.metric(label=f"{emoji} {name}", value=f"{price:,.2f}", delta=f"{change:.2f}%")
        else:
            st.write(f"{name}: Loading...")
            st.caption("Thodi der me aa jayega")
    i += 1

st.info("💡 Tip: LEGEND CAN DONT NEED ANY TIP UNDERSTAND.")
st.divider()

# ========== SECTION 2: CSIR + INVENTION + STARTUP ==========
st.header("🔬 2. CSIR + New invention + Startup")

tab1, tab2, tab3 = st.tabs(["🇮🇳 CSIR India", "💡 New Invention", "🚀 New Startup"])

with tab1:
    show_news_box("What New to CSIR ?", "CSIR India invention patent")
    show_news_box("CSIR - New Diwali / Technology", "CSIR new technology India")

with tab2:
    show_news_box("What is New Invente in World?", "new invention technology breakthrough")
    show_news_box("What Is New In AI?", "new AI artificial intelligence launch")

with tab3:
    show_news_box("Which new Startup Started?", "new startup funding launched India")
    show_news_box("which startup Get a Funding?", "startup funding raised")

st.divider()

# ========== SECTION 3: DUNIYA KI NEWS ==========
st.header("🌎 3. World Newz")

col_a, col_b = st.columns(2)

with col_a:
    show_news_box("🇮🇳 India News", "India")

with col_b:
    show_news_box("🌍 World News", "world news breaking")

st.divider()

# ========== SECTION 4: SEARCH ==========
st.header("🔍 4. FOUND ANY INFO - IN ONE PLACE")
st.write("WRITE SOMETHING, I FOUND ANY INFO FOR YOU SIR.")

search = st.text_input("PLEASE ASK ME ANYTHING - EX: ISRO, AI, Gold, Elon Musk, CSIR...ECT.")

if search:
    st.write(f"about**'{search}'**in world :")
    show_news_box(f"Result for: {search}", search)

st.divider()
st.success("✅ BRO, YOUR DASHBORD IS COMPLETE . YOU INTRESTED THIS THING YOU ARE NOT A NORMAL PERSON.")

# Refresh Button
if st.button("🔄 enter for refresh"):
    st.rerun()

#my modification

st.divider()

st.header("TELL ME YOUR EXCUSESS")
st.write("say some thing, MC ")
enter = st.text_input("give me your feedback")
if enter:
    print(enter)
    st.success(f"nice your feedback , i try to made someone better")