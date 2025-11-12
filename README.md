# 🧮 Credit Analysis: SQL + Python Visualizations

This project combines **SQL queries** and **Python analysis** to explore a fictional credit dataset.  
The SQL scripts generate `.csv` files used by Python for visual insights about customer profiles, credit limits, and spending behavior.

---

## 📂 Project Structure
├── data/  
│   └── credito.csv  
├── sql/  
│   ├── count_by_annual_salary.csv  
│   └── count_by_gender.csv  
│   └── top_credit_limits_by_education_card_gender.csv  
│   └── transaction_stats_by_gender.csv  
│   └── average_metrics_by_gender_and_salary.csv  
├── scripts/  
│   └── generate_plots.py  
├── plots/  
│   ├── gender_distribution.png  
│   ├── avg_limit_by_card.png  
│   ├── credit_limit_distribution.png   
│   ├── limit_vs_transactions.png  
│   ├── avg_transactions_by_education.png  
│   └── age_distribution.png  
├── .gitignore  
└── README.md  

---

## 🎯 Project Goal

Analyze and visualize customer credit data to answer key questions:
- Which salary ranges have the highest transaction values?
- Do credit limits vary significantly by card type?
- Is there a relationship between credit limit and total spending?
- What are the typical profiles by gender and education?

---

## 🧾 SQL Data Creation and Exploration

The dataset was extracted and cleaned through SQL queries (Athena syntax).

### 🏗️ Table Creation
```sql
CREATE EXTERNAL TABLE IF NOT EXISTS default.credito ( 
  `idade` int,
  `sexo` string,
  `dependentes` int,
  `escolaridade` string,
  `estado_civil` string,
  `salario_anual` string,
  `tipo_cartao` string, 
  `qtd_produtos` bigint,
  `iteracoes_12m` int,
  `meses_inativo_12m` int,
  `limite_credito` float,
  `valor_transacoes_12m` float,
  `qtd_transacoes_12m` int 
)
ROW FORMAT SERDE 'org.apache.hadoop.hive.serde2.OpenCSVSerde'
WITH SERDEPROPERTIES (
  'separatorChar' = ',',
  'quoteChar' = '"',
  'escapeChar' = '\\'
)
STORED AS TEXTFILE
LOCATION 's3://'
TBLPROPERTIES ('skip.header.line.count'='1');
```
---

### 📊 Analytical Queries
- You can check the results from these codes at the '/sql' files.

```sql
-- Top credit limits by group
SELECT MAX(limite_credito) AS limite_credito, escolaridade, tipo_cartao, sexo 
FROM credito 
WHERE escolaridade != 'na' AND tipo_cartao != 'na'
GROUP BY escolaridade, tipo_cartao, sexo
ORDER BY limite_credito DESC
LIMIT 10;

-- Transaction stats by gender
SELECT MAX(valor_transacoes_12m) AS highest_spend,
       AVG(valor_transacoes_12m) AS avg_spend,
       MIN(valor_transacoes_12m) AS min_spend,
       sexo
FROM credito 
GROUP BY sexo;

-- Averages by gender and salary range
SELECT AVG(qtd_produtos) AS avg_products,
       AVG(valor_transacoes_12m) AS avg_transactions,
       AVG(limite_credito) AS avg_limit,
       sexo,
       salario_anual
FROM credito 
WHERE salario_anual != 'na'
GROUP BY sexo, salario_anual
ORDER BY AVG(valor_transacoes_12m) DESC;
```
---

## 🐍 Python Analysis
- The main Python script (scripts/generate_plots.py) creates data visualizations from the CSV exported via SQL. 
- You can check the plots in '/plots' files from this project, along with the code used to develop them.

## 🧩 Licence and Context
- This project is licensed under the MIT License
- This project was developed for a data analysis course at EBAC School.