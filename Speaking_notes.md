# Speaking notes · 2 minutes

**Opening**

Good morning. I’m Aman Verma, a second-year B.Tech CSE student, roll number 2500320100163. My project is the Sales Performance Dashboard. I wanted to find out why sales increased in 2018. Did customers place more orders, or did they spend more each time?

**Show the five cards**

I analysed four years of US retail sales. There are 9,800 product lines across 4,922 orders from 793 customers. Counting each row as an order would give the wrong average. I divided total sales by distinct orders to get $459.48 per order.

**Show the schema**

I used pandas to check dates, missing fields, duplicate line IDs and negative sales. Eleven records were missing postal codes, but each still had a region. Keeping them preserved the sales total. My Oracle design connects each sales line to a customer, product, region and date. Power BI uses an embedded copy of the cleaned data, so I can present offline.

**Select West and clear it again**

The West leads with about $710,220 in sales and 1,587 orders. But East has the highest average order value at $489.06. That distinction matters when deciding where to test product bundles.

**Point to November 2018**

This peak is November 2018, with nearly $118,000 in sales. For the full year, sales rose 20.3%. The number of orders grew 28.3%, while spending per order fell 6.2%. More orders explain the growth. I would check whether the November peak repeats before increasing inventory.

**Close**

Power BI matched the source total exactly. I also checked the SQL calculations locally with SQLite. The Oracle scripts are ready for a database run. Thank you.

## Likely questions

- **Why use a generated key?** Thirty-two product IDs have multiple names. The combined ID, name and category distinguish the products and prevent duplicate joins.
- **What does the window function do?** LAG brings the previous month’s sales onto the current row. ROW_NUMBER assigns a position after sorting product revenue.
- **Why use DAX measures?** The five figures recalculate when someone changes a slicer.
- **Can we infer profit?** The source contains sales but lacks costs. High revenue alone cannot establish profitability.
- **What did you test?** I introduced a duplicate, a missing region, a negative amount and an impossible date. The cleaning function rejected all four. I also checked 48 monthly totals, the top ten products and the West filter.
