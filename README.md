# 📄 Vendor Performance & Inventory Optimization Analytics: Executive Report

**Industry Focus:** Retail & Wholesale Supply Chain  
**Core Stack:** PostgreSQL, Python, Power BI  

---

## 1. Executive Summary
In the retail and wholesale industries, efficient inventory and sales management are paramount to maximizing profit margins. This project aims to identify operational bottlenecks, specifically focusing on inventory turnover, vendor dependency, and pricing strategies. By leveraging SQL for extraction, Python for EDA, and Power BI for visualization, this project presents a data-driven strategy to reduce locked capital and optimize supply chain operations. The analysis was prompted by the identification of $2.7 million in unsold capital, a significant opportunity cost that signals the need for a fundamental shift in the procurement and inventory management strategies.

**The strategic insights are categorized into three core pillars:**
* **Vendor Concentration Risk:** Addressing the vulnerability created by a high reliance on a small subset of suppliers.
* **Procurement Optimization:** Leveraging data to mandate bulk purchasing and secure substantial unit cost reductions.
* **Inventory Efficiency:** Unlocking liquidity by addressing slow-moving stock and optimizing the pricing of premium niche brands.

---
## 2. Business Problem & Project Scope
The organization has historically operated under risks associated with inefficient pricing, stagnant inventory turnover, and a precarious dependency on a limited vendor pool. These factors have constrained cash flow and prevented the maximization of gross profit margins.

**The project scope focused on four primary strategic objectives:**
* **Brand Correction:** Identifying underperforming brands that require immediate promotional or pricing adjustments.
* **Profitability Mapping:** Determining which vendors provide the most significant contributions to gross profit.
* **Cost Analysis:** Quantifying the financial impact of bulk purchasing on reducing unit acquisition costs.
* **Capital Recovery:** Reducing holding costs and recovering locked capital through a comprehensive inventory turnover assessment.

## 3. Data Methodology & Technical Architecture
Deployed a professional-grade ETL pipeline and analytical framework to transform raw data into a standardized executive reporting suite.

### 3.1 ETL Pipeline & Data Transformation

1. **Data Ingestion:** Aggregated data from a 2GB relational database (SQL) encompassing purchase, sales, and inventory records.

2. **Processing & Optimization:** Processed over 10 million raw records using Python. Through rigorous cleaning and aggregation, transformed this large-scale data into a high-performance analytical dataset of 10,692 refined records.

3. **Feature Engineering:** Developed custom metrics to quantify operational health, including:

* **Stock Turnover:** The ratio of units sold to units purchased.
* **Gross Profit:** The realized dollar profit per transaction.
* **Unsold Inventory Value:** Calculated as (Total Purchase Quantity - Total Sales Quantity) * Purchase Price to identify precisely where capital is stagnant.

### 3.2 Data Cleaning
To maintain statistical significance, records with anomalous or missing values (zero purchase prices, zero sales quantities) were dropped. The dataset was refined to ensure `Gross Profit > 0` and `Profit Margin > 0`.

<img width="964" height="603" alt="Data Cleaning and Summary Statistics" src="https://github.com/user-attachments/assets/60d97765-c5cb-420c-9768-3e5c600dbde9" />

*Figure 1: Initial summary statistics and data shape post-cleaning.*

**Summary Statistics Insights:**
1. **Negative & Zero Values:**

  * ***Gross Profit:*** Minimum value is -52,002.78, indicating losses. Some products or transactions may be selling at a loss due to high costs or selling at discounts lower than the purchase price..
  * ***Profit Margin:*** Has a minimum of -∞, which suggests cases where revenue is zero or even lower than costs.
  * ***Total Sales Quantity & Sales Dollars:*** Minimum values are 0, meaning some products were purchased but never sold. These could be slow-moving or obsolete stock.

<img width="1101" height="731" alt="Screenshot 2026-06-02 131737" src="https://github.com/user-attachments/assets/4f3c50ca-c6c8-4239-b273-08234a70101c" />

*Figure 2: Outlier Identification in Numeric Features.*

2. **Outliers Indicated by High Standard Deviations:**

* **Purchase & Actual Prices:** The max values (5,681.81 & 7,499.99) are significantly higher than the mean (24.39 & 35.64), indicating potential premium products.
* **Freight Cost:** Huge variation, from 0.09 to 257,032.07, suggests logistics inefficiencies or bulk shipments.
* **Stock Turnover:** Ranges from 0 to 274.5, implying some products sell extremely fast while others remain in stock indefinitely. Value more than 1 indicates that Sold quantity for that product is higher than purchased quantity due to either sales are being fulfilled from older stock.
---

## 4. Key Research Findings & Exploratory Data Analysis (EDA)

### 4.1 Target Brands (High Margin, Low Sales Volume)
A critical segment of the analysis involved identifying "hidden gems" within the product portfolio. I discovered **198 unique brands** that are underperforming in sales (below the 15th percentile) but yield exceptionally high profit margins (above the 85th percentile, >64%). These brands represent untapped potential; while they are profitable per unit, their low turnover suggests they are currently being overlooked by the broader customer base.

<img width="783" height="465" alt="Target Brands Scatter Plot" src="https://github.com/user-attachments/assets/76d224f5-f083-4ba6-a89d-bec36cc513b4" />

*Figure 3: Scatter plot isolating the 198 high-margin, low-volume target brands.*

### 4.2 Supply Chain Vulnerability: Vendor Dependency
An analysis of the procurement distribution revealed a significant bottleneck. Out of 119 active vendors, the **top 10 vendors account for 65.69% of the total purchase volume**, with Diageo alone contributing nearly 16%. This extreme concentration creates a high-stakes vulnerability; any supply chain disruption or price hike from these ten partners would have a catastrophic impact on business continuity.

<img width="935" height="460" alt="vendors contributions to total purchase" src="https://github.com/user-attachments/assets/0349d32a-d10a-48c4-b343-18fbac2130e8" />

*Figure 4: Cumulative purchase contribution highlighting the heavy reliance on the top 10 vendors.*

### 4.3 Variable Relationships: Pricing & Turnover
To understand the underlying factors affecting profitability, a correlation matrix was generated.

<img width="920" height="693" alt="correlation heatmap" src="https://github.com/user-attachments/assets/a22121b9-98c1-4b86-a9fc-f08e878fc0f8" />

*Figure 5: Heatmap showing the correlation between sales, purchase prices, and profit margins.*

### 4.4 Procurement Optimization
The data confirms that transitioning from small to large order sizes results in a 72% cost reduction in unit pricing.

<img width="793" height="483" alt="Imapct of Bulk Purchasing" src="https://github.com/user-attachments/assets/124e01be-7dd7-4d16-9a47-948a3e5e1e8b" />

*Figure 6: Imapct of Bulk Purchasing in Unit Cost*
* **Vendors buying in bulk (Large Order Size) get the lowest unit price ($10.78 per unit), meaning higher margins if they can manage inventory efficiently.**
* **The price difference between Small and Large orders is substantial (~72% reduction in unit cost).**
* **This suggests that bulk pricing strategies successfully encourage vendors to purchase in larger volumes, leading to higher overall sales despite lower per-unit revenue.**

### 4.5 Inventory Efficiency & Capital Risk

The most pressing finding is the $2.7 million in unsold capital. This represents a massive opportunity cost, where liquid capital is currently trapped in slow-moving inventory. This stagnation limits our ability to reinvest in high-growth categories.

<img width="1194" height="484" alt="top 10 unsold inventory contributor" src="https://github.com/user-attachments/assets/f4fcea2c-fdba-4604-acd4-a24b8d08c073" />

*Figure 7: Top Vendors Contribution to Unsold Inventory*

---

## 5. Statistical Validation (Hypothesis Testing)

**Hypothesis:**

* **$H_0$ (Null Hypothesis):** There is no significant difference in the mean profit margins of top-performing and low-performing vendors.
* **$H_1$ (Alternative Hypothesis):** The mean profit margins of top-performing and low-performing vendors are significantly different.

T-Statistic: -17.6695, P-Value: 0.0000
Reject H0: There is a significant difference in profit margins between top and low-performing Vendors.

**To ensure the integrity of these findings, I conducted Two Sample T-tests and a 95% confidence interval analysis.**

* **The Performance Paradox:** A counter-intuitive trend was identified where low-performing vendors (by sales volume) maintain significantly higher profit margins (40%–42%) compared to high-performing vendors (30%–31%). This confirms that our lower-volume vendors are likely specializing in premium or niche products.

* **Statistical Significance:** The P-value validates that the difference in profit structures between these vendor tiers is statistically significant, confirming that our premium niche brands require a distinct strategic approach compared to high-volume commodities.

<img width="861" height="474" alt="Confidence Interval & Distribution" src="https://github.com/user-attachments/assets/de3d856d-2e79-4e21-a086-50b44de8d6a0" />

*Figure 8: Profit margin distribution between top and low-performing vendors.*
* The confidence interval for low-performing vendors (40.48% to 42.62%) is significantly higher than that of top-performing vendors (30.74% to 31.61%).
* This suggests that vendors with lower sales tend to maintain higher profit margins, potentially due to premium pricing or lower operational costs.
* For High-Performing Vendors: If they aim to improve profitability, they could explore selective price adjustments, cost optimization, or bundling strategies.
* For Low-Performing Vendors: Despite higher margins, their low sales volume might indicate a need for better marketing, competitive pricing, or improved distribution strategies.

---

## 6. Power BI Interactive Dashboard
The strategic insights extracted from the exploratory data analysis (EDA) were translated into a high-performance, interactive Power BI dashboard designed for executive monitoring and data-driven decision-making.

<img width="1284" height="718" alt="Power BI Dashboard Overview" src="https://github.com/user-attachments/assets/35ce5b93-68b1-4804-bc83-d80d759a0f3a" />

*Figure 9: Executive Power BI Dashboard showcasing total sales, locked capital, and vendor performance.*

**Key Dashboard KPIs:**
* **Total Sales:** $441.41 Million
* **Locked Capital (Unsold):** $2.7 Million tied to slow-turnover inventory.
* **Total Purchase:** $307.34 Million
* **Gross Profit:** $134.07 Million
* **Profit Margin:** 30.37%

#### Key Business Insights & Actionable Recommendations

* **Supply Chain Concentration Risk:** The top 10 vendors account for **65.7%** of total purchase contributions, led dominantly by *Diageo North America Inc* ($68M). While highly profitable, establishing secondary vendors is recommended to mitigate single-source dependency risks.
* **Capital Optimization (Dead Stock):** A total of **$2.71M** is currently locked in unsold capital. Vendors like *Dunn Wine Brokers* and *Circa Wines* exhibit the lowest stock turnover rates (< 0.77), indicating slow-moving inventory. Immediate clearance strategies or procurement cuts should be applied here.
* **Underperforming Asset Identification:** The **Low Performing Brands** matrix successfully flags assets falling below the 15th percentile threshold in both Sales Volume and Profit Margin (highlighted in **Red**). These specific brands should undergo contract renegotiation or rationalization.

#### Interactive Features (User Guide)
* **Cross-Filtering:** Clicking on any vendor segment within the *Purchase Contribution* donut chart dynamically updates the entire dashboard to reflect that vendor's specific brand health and market share.
* **Dynamic Scatter Navigation:** Hovering over individual data points in the performance matrix reveals real-time margin and total sales metrics for micro-level brand evaluation.

---

## 7. Strategic Recommendations

1. **Targeted Price Re-evaluation:** Initiate minor promotional campaigns for the 198 high-margin, underperforming brands. Small boosts in sales volume here will exponentially increase total gross profit.
2. **De-risk Vendor Ecosystem:** Diversify procurement sources to reduce the 65.69% dependency on the top 10 vendors, mitigating the risk of supply chain disruptions.
3. **Liquidate Stagnant Stock:** Implement "Clearance Sales" or product bundling strategies targeting the bottom-tier vendors to immediately release the **$2.7 Million** locked in illiquid inventory.
4. **Leverage Bulk Contracts:** Continue bulk purchasing to maintain a 72% reduction in unit costs, but align these bulk orders strictly with automated demand forecasting to prevent future overstocking.

---

## 8. Conclusion

By implementing these recommendations, the organization can be transition from a high-risk, 10-vendor-dependent model to a diversified, bulk-optimized operation. Addressing the $2.7M opportunity cost and optimizing the 198 premium brands identified will ensure sustainable profitability and capital health.
