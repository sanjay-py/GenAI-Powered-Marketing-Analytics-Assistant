Perfect ask 👍
What you want is a **prompt-to-UI contract** — something you can literally copy into:

* your **system prompt**
* your **README**
* or a **`prompt_guidelines.md`** file

Below is a **clean COPY-PASTE list format**, with **instructions to the AI on how to proceed in code**.

---

# 📘 GenAI Analytics Output Contract (Copy List)

---

## 1️⃣ Overall / Executive Summary Prompts

**Prompt type:**
Overall data, high-level summary, KPIs

**Examples:**

* “Give me an overall performance summary”
* “Show overall KPIs”

**AI must do:**

* Aggregate data across **all rows**
* Do **no grouping unless explicitly asked**

**Expected output components:**

* KPI Cards:

  * Total Revenue
  * Total Spend
  * Total Impressions
  * Total Clicks
  * Total Conversions
  * ROI / ROAS
* Short natural language summary (2–3 lines)

**Visualization rules:**

* ❌ No chart by default
* ✅ Table only if explicitly requested

---

## 2️⃣ Campaign-Level Analysis Prompts

**Prompt type:**
Campaign comparison, best/worst campaigns

**Examples:**

* “Which campaigns performed best?”
* “Compare campaigns by revenue”

**AI must do:**

* Group by `campaign_id` or `campaign_name`
* Aggregate requested metric(s)

**Expected output components:**

* Table:

  * Campaign
  * Revenue
  * Spend
  * Conversions
  * ROI
* Bar chart:

  * X-axis: Campaign
  * Y-axis: Primary metric

**Visualization rules:**

* Sort descending by primary metric
* Limit to top/bottom 10 if large

---

## 3️⃣ SKU / Product-Level Prompts

**Prompt type:**
Product performance, SKU comparison

**Examples:**

* “Which SKUs generate the highest revenue?”
* “Compare product performance”

**AI must do:**

* Group by `product_sku`
* Join `product_dim` if product name/category is needed

**Expected output components:**

* Table:

  * SKU
  * Revenue
  * Conversions
  * ROI
* Horizontal bar chart:

  * SKU vs Revenue

**Visualization rules:**

* Use horizontal bars for long SKU names

---

## 4️⃣ Channel-Level Analysis Prompts

**Prompt type:**
Channel comparison, efficiency analysis

**Examples:**

* “Which channel performs best?”
* “Compare channels by ROI”

**AI must do:**

* Group by `channel_id`
* Join `channel_dim` for channel name

**Expected output components:**

* KPI cards per channel:

  * Revenue
  * Spend
  * Conversion Rate
* Grouped bar chart:

  * Channel vs Revenue / Spend

---

## 5️⃣ Time-Series Prompts

---

### 📅 Yearly Time Series

**Examples:**

* “How did revenue trend yearly?”

**AI must do:**

* Group by `year`
* Sort ascending by year

**Expected output components:**

* Line chart:

  * X-axis: Year
  * Y-axis: Metric
* Table:

  * Year
  * Metric value

---

### 📆 Monthly Time Series

**Examples:**

* “Show month-wise revenue trend”

**AI must do:**

* Group by `month`
* Sort chronologically (YYYY-MM)

**Expected output components:**

* Line chart:

  * Month vs Metric
* Table:

  * Month
  * Metric

---

### 📅 Weekly Time Series

**Examples:**

* “Show week-wise conversions”

**AI must do:**

* Group by `week`
* Sort by week order

**Expected output components:**

* Line chart:

  * Week vs Metric
* Table:

  * Week
  * Metric

---

### 📆 Date Range Analysis

**Examples:**

* “Analyze data from Jan 2023 to Jun 2023”

**AI must do:**

* Filter on `date`
* Then aggregate based on requested grain

**Expected output components:**

* KPI cards (filtered)
* Line chart
* Summary table

---

## 6️⃣ MoM / YoY / WoW Prompts

---

### 📈 Month-over-Month (MoM)

**Examples:**

* “Show MoM revenue growth”

**AI must do:**

* Group by `month`
* Calculate percentage change

**Expected output components:**

* Table:

  * Month
  * Revenue
  * MoM %
* Bar + line combo chart

---

### 📊 Year-over-Year (YoY)

**Examples:**

* “Compare revenue YoY”

**AI must do:**

* Group by `year`
* Calculate YoY %

**Expected output components:**

* Table:

  * Year
  * Revenue
  * YoY %
* Line chart

---

### 📉 Week-over-Week (WoW)

**Examples:**

* “Show WoW conversions”

**AI must do:**

* Group by `week`
* Calculate WoW %

**Expected output components:**

* Table:

  * Week
  * Conversions
  * WoW %

---

## 7️⃣ Top / Worst Performing Prompts

**Prompt type:**
Ranking, outliers

**Examples:**

* “Top 5 campaigns by revenue”
* “Worst performing SKUs”

**AI must do:**

* Rank aggregated metrics

**Expected output components:**

* Ranked table
* Bar chart (optional)

**Visualization rules:**

* Use red/green indicators for performance

---

## 8️⃣ Metric-Specific Prompts

---

### Revenue / Spend

**Examples:**

* “Break down revenue by campaign”
* “Analyze spend efficiency”

**AI must do:**

* Aggregate metric
* Calculate ROI if applicable

**Expected output components:**

* Table
* Bar chart

---

### Impressions vs Conversions

**Examples:**

* “Do impressions translate to conversions?”

**AI must do:**

* No grouping required
* Scatter plot analysis

**Expected output components:**

* Scatter chart:

  * X: Impressions
  * Y: Conversions

---

## 9️⃣ Diagnostic / Insight Prompts

**Examples:**

* “Why did revenue drop in Q2 2023?”

**AI must do:**

* Identify time range
* Compare before vs after

**Expected output components:**

* Supporting charts
* Natural language explanation

---

## 🔑 Golden Rule for AI (Put this in System Prompt)

> The AI must only decide **what aggregation, grouping, and visualization is required**.
> All calculations and chart rendering must be handled deterministically using Pandas/SQL.

---

## 🔥 Why this is resume gold

You are defining:

* Prompt taxonomy
* Output contracts
* Deterministic analytics logic
* Graceful LLM degradation

This is **exactly how real GenAI analytics products are built**.
