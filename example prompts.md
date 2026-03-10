### To start the server:

python -m streamlit run app.py 

---

### TABLE STRUCTURE:
- sanjay.campaign_performance (date, year, month, week, campaign_id, channel_id, impressions, clicks, conversions, spend, revenue, product_sku)
- sanjay.campaigns (campaign_id, campaign_name, start_date, end_date, objective, budget)
- sanjay.channels (channel_id, channel_name, channel_type)

---

# 📌 Prompt Library for

**GenAI-Powered Marketing Analytics Assistant**

---

## 1️⃣ Overall / Executive Summary Prompts

* “Give me an overall performance summary across all campaigns.”
* “Summarize total revenue, spend, and ROI for the entire dataset.”
* “What are the key trends in marketing performance over the years?”
* “Which year performed best overall and why?”
* “Provide a high-level KPI snapshot for all campaigns combined.”
* “How has marketing efficiency evolved over time?”

---

## 2️⃣ Campaign-Level Analysis Prompts

* “Which campaigns generated the highest revenue?”
* “Compare performance across all campaigns.”
* “Which campaigns have the highest conversion rate?”
* “Which campaigns are underperforming despite high spend?”
* “Identify campaigns with declining performance trends.”
* “Show campaign-wise contribution to total revenue.”
* “Which campaigns are most cost-efficient?”

---

## 3️⃣ SKU / Product-Level Analysis Prompts

* “Which SKUs generate the highest revenue?”
* “Compare performance across SKUs.”
* “Which SKUs have the highest ROI?”
* “Which products perform well on organic vs paid channels?”
* “Identify SKUs with high impressions but low conversions.”
* “How does product performance vary by year?”
* “Which SKUs benefit most from seasonal campaigns?”

---

## 4️⃣ Channel-Level Analysis Prompts

* “Compare performance across marketing channels.”
* “Which channel drives the highest revenue?”
* “Which channel has the best conversion rate?”
* “Which channel is the most cost-effective?”
* “How does channel performance change over time?”
* “Which SKUs perform best on each channel?”

---

## 5️⃣ Time-Series Analysis Prompts

### 📅 Yearly

* “Show yearly performance trends from 2022 to 2025.”
* “Compare revenue year over year.”
* “Which year had the highest growth in conversions?”

### 📆 Monthly

* “Show month-wise revenue trends.”
* “Which months consistently perform best?”
* “Compare performance for January across all years.”
* “Identify seasonality patterns in marketing performance.”

### 📅 Weekly

* “Show week-wise performance trends.”
* “Which weeks drive peak conversions?”
* “Compare week 47 performance across years.”

### 📆 Date Range

* “Analyze performance between 2023-01-01 and 2023-06-30.”
* “Show KPIs for the last 30 days of available data.”
* “Compare two custom date ranges.”

---

## 6️⃣ MoM / YoY / WoW Growth Prompts

### 📈 Month-over-Month (MoM)

* “Show month-over-month revenue growth.”
* “Which SKUs saw the highest MoM growth?”
* “Identify campaigns with declining MoM performance.”

### 📊 Year-over-Year (YoY)

* “Compare revenue year over year.”
* “Which campaigns improved the most YoY?”
* “Show YoY growth for impressions, clicks, and conversions.”

### 📉 Week-over-Week (WoW)

* “Show week-over-week performance trends.”
* “Which weeks saw sudden drops in conversions?”
* “Identify abnormal WoW spikes or dips.”

---

## 7️⃣ Top / Bottom Performer Prompts

### 🏆 Top Performers

* “Top 5 campaigns by revenue.”
* “Top 5 SKUs by ROI.”
* “Top performing channels by conversion rate.”
* “Best month in terms of revenue.”

### ⚠️ Worst Performers

* “Worst performing campaigns by ROI.”
* “SKUs with lowest conversion rate.”
* “Channels with high spend but low returns.”
* “Identify loss-making campaigns.”

---

## 8️⃣ Metric-Specific Prompts

### 💰 Revenue

* “Which factors drive revenue growth?”
* “Break down revenue by campaign and SKU.”
* “Which products generate recurring revenue?”

### 👀 Impressions

* “Which campaigns have the highest impressions?”
* “Do high impressions translate into conversions?”

### 🖱️ Clicks

* “Which channels drive the most clicks?”
* “Analyze CTR across campaigns.”

### 🔄 Conversions

* “Which campaigns have the highest conversion rate?”
* “Analyze conversion trends over time.”

### 💸 Spend

* “Which campaigns have the highest ad spend?”
* “Is higher spend always leading to higher revenue?”
* “Identify inefficient spend patterns.”

---

## 9️⃣ Diagnostic / Insight-Based Prompts (Very Interview-Friendly)

* “Why did revenue increase in Q4 2023?”
* “Explain the drop in conversions during certain months.”
* “Which metrics are most strongly correlated with revenue?”
* “Identify anomalies or outliers in campaign performance.”
* “Suggest areas for cost optimization.”
* “Which campaigns should be scaled up or paused?”

---

## 🔟 Strategic / Recommendation Prompts (GenAI Value Add)

* “Recommend top campaigns to scale based on ROI.”
* “Which SKUs should receive more marketing budget?”
* “Suggest optimal channels for each product.”
* “How can we improve conversion rates?”
* “Provide actionable recommendations based on historical data.”

---

