# Financial Services CAC Performance Analysis – 2024

**Author:** Vaibhav Pandey 
**Email:** 23f3004149@ds.study.iitm.ac.in  

This repository contains a data-driven review of customer acquisition cost (CAC) for a financial services company in 2024, prepared with assistance from LLM tools (e.g., ChatGPT Codex / Jules).

## 1. Dataset

Quarterly CAC (2024):

- **Q1:** 226.65  
- **Q2:** 226.79  
- **Q3:** 228.98  
- **Q4:** 231.03  

**Average CAC (2024): `228.36`**  
**Industry benchmark target:** `150.00`

A small synthetic channel-level dataset (Search, Social, Display, Email, Affiliates) is also used to illustrate how CAC can differ by digital marketing channel.

## 2. Key Findings

1. **CAC is consistently above the industry benchmark.**  
   - Average CAC is **228.36**, which is **78.36** above the target of 150.  
   - This means the company is operating at **~52% higher CAC** than the industry benchmark.

2. **Upward trend across the year.**  
   - Q1 → Q4 CAC rises from **226.65** to **231.03**.  
   - There is no quarter where CAC moves meaningfully toward the target; the trend is slightly but consistently upwards.

3. **Structural rather than seasonal problem.**  
   - The lack of any quarter near the benchmark suggests that the issue is not a one-off spike or seasonal anomaly.  
   - Instead, the acquisition engine (targeting, bidding, channel mix, and funnel efficiency) is systematically inefficient.

4. **Channel-level illustration (synthetic).**  
   - When looking at example digital channels, paid media like **Search Ads** and **Social Ads** show higher CAC than channels like **Email** and **Affiliates**.  
   - This supports the hypothesis that better channel allocation and funnel optimization could significantly reduce blended CAC.

## 3. Business Implications

1. **Margin compression and profitability risk.**  
   - Operating at ~52% above the industry CAC benchmark directly squeezes contribution margins per customer.  
   - To maintain profitability, the company must either (a) charge higher prices, (b) cross-sell more products, or (c) accept lower margins — none of which is strategically ideal in a competitive financial services market.

2. **Growth becomes more expensive to sustain.**  
   - If current CAC trends continue, scaling acquisition will require disproportionately larger marketing budgets.  
   - This reduces flexibility for investments in product innovation, customer experience, and retention initiatives.

3. **Competitive disadvantage.**  
   - Competitors closer to the 150 CAC benchmark can profitably acquire more customers for the same budget.  
   - Over time, this translates into higher market share for them and higher opportunity cost for us.

## 4. Recommendations to Reach the Target CAC of 150

The core strategic objective is to **optimize digital marketing channels** and overall acquisition efficiency to bring the **average CAC down from 228.36 to 150**.

### 4.1 Channel Mix Optimization

- **Shift budget away from low-ROAS / high-CAC channels** (e.g., underperforming display or social campaigns) toward channels that demonstrate lower CAC and higher intent (e.g., branded search, high-performing affiliates, email nurtured leads).  
- Introduce a **test-and-learn framework** (A/B tests) for:
  - New audiences
  - Creative variations
  - Landing page experiences

### 4.2 Improve Targeting and Bidding Strategy

- **Refine audience targeting** using first-party data and predictive models (e.g., lookalikes based on high-LTV customers).  
- Move from broad bidding strategies to:
  - Value-based bidding (optimize for expected CLTV, not just clicks or leads)  
  - Tighten negative keywords and exclusion lists to reduce waste.

### 4.3 Funnel & Conversion Rate Optimization (CRO)

- Audit the **end-to-end digital funnel** (ad → landing page → application → approval) and identify drop-off points.  
- Implement:
  - Faster, mobile-optimized onboarding flows  
  - Simplified forms, pre-filled where possible  
  - Clearer messaging of product benefits and fees  
- Even a modest uplift in conversion rate can meaningfully reduce CAC without increasing spend.

### 4.4 Creative & Message Optimization

- Systematically test:
  - Different value propositions (e.g., low fees, rewards, speed of approval)  
  - Ad formats and creatives (video vs static, carousel vs single image)  
- Align creatives and landing pages tightly with user intent to reduce bounce and improve lead quality.

### 4.5 Measurement, Attribution, and Governance

- Implement or refine **multi-touch attribution** to understand which touchpoints actually drive conversions.  
- Standardize **CAC reporting by channel and campaign** so that decision-makers can:
  - Quickly pause underperforming campaigns  
  - Scale winners with confidence  
- Introduce **CAC guardrails** (e.g., auto-pause rules when CAC crosses a defined threshold).

## 5. Files in This Repository

- `analysis.py`  
  - Loads quarterly CAC data  
  - Computes summary statistics (average CAC, gap vs benchmark, % above target)  
  - Generates:
    - `cac_trend_vs_benchmark.png` – CAC by quarter vs industry target  
    - `channel_cac_comparison.png` – Synthetic channel-level CAC vs industry target  

- `cac_trend_vs_benchmark.png`  
  - Line plot showing quarterly CAC and the 150 target benchmark.

- `channel_cac_comparison.png`  
  - Bar chart of synthetic channel-level CAC vs industry benchmark, used to illustrate how reallocation and optimization can reduce blended CAC.

## 6. Use of LLMs

This analysis, including both the Python code and this data story, was prepared with assistance from LLM tools (such as ChatGPT Codex / Jules). The objective was to rapidly explore the CAC trend, interpret the business impact, and identify practical strategies to **optimize digital marketing channels** and move toward the target CAC of 150.
