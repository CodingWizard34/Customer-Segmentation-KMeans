\# Customer Segmentation using K-Means Clustering

\## Project Overview This project performs customer segmentation using
\*\*K-Means clustering\*\* on more than \*\*1,000 customer records\*\*
to identify distinct and actionable customer groups. The goal is to
analyze customer purchasing behavior and demographic attributes to
support data-driven marketing and business decision-making.

\-\--

\## Dataset Description

\### Base Dataset The project uses the \*\*Mall Customer Segmentation
Dataset\*\* obtained from Kaggle, which contains customer demographic
and spending behavior information.

\*\*Dataset Link:\*\*
https://www.kaggle.com/datasets/vjchoudhary7/customer-segmentation-tutorial
or search customer segmentation on google , you will find it

\### Original Features - CustomerID - Gender - Age - Annual Income
(k\$) - Spending Score (1--100)

\### Dataset Expansion The original dataset contains a limited number of
records (\~200). Since real-world customer data is often restricted due
to privacy concerns, the dataset was \*\*synthetically expanded\*\* to
simulate a realistic business environment.

A controlled noise-based approach was used to generate additional
records while preserving the original data distribution and patterns.

\*\*Final Dataset Size:\*\* 1,000+ records

Dataset Generation Steps

1\. Download \`Mall_Customers.csv\` from Kaggle. 2. Place the file
inside the \`data/\` directory. 3. Run the dataset expansion script:
\`\`\`bash python scripts/expand.py
