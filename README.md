# 🗄️ AI SQL Query Generator

An AI-powered SQL Query Generator that converts natural language requests into SQL queries using Google's Gemini AI. This application helps developers, analysts, and students generate SQL queries quickly without manually writing SQL syntax.

## 🚀 Features

* Natural Language to SQL Conversion
* Support for MySQL
* Support for PostgreSQL
* Support for SQL Server
* AI-Powered Query Generation
* Beginner-Friendly Interface
* Instant SQL Generation

## 🛠️ Tech Stack

* Python
* Streamlit
* Google Gemini AI
* Prompt Engineering

## 📂 Project Structure

ai-sql-query-generator/

├── app.py

├── requirements.txt

├── README.md

├── src/

│ ├── sql_generator.py

│ ├── validator.py

│ └── prompts.py

└── screenshots/

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/summykumari567/ai-sql-query-generator.git
cd ai-sql-query-generator
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows

```bash
venv\Scripts\activate
```

Linux/Mac

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## 🔑 API Setup

Open:

```text
src/sql_generator.py
```

Replace:

```python
YOUR_GEMINI_API_KEY
```

with your Gemini API key.

## ▶️ Run Application

```bash
streamlit run app.py
```

## 📖 How It Works

1. Enter a database-related requirement.
2. Select database type.
3. Click Generate SQL.
4. AI converts the requirement into SQL.
5. Copy and use the generated query.

## 💡 Example Inputs

Input:

```text
Show all employees earning more than 50000.
```

Output:

```sql
SELECT *
FROM employees
WHERE salary > 50000;
```

Input:

```text
Find top 10 customers by total purchase amount.
```

Output:

```sql
SELECT customer_id,
SUM(amount) AS total_amount
FROM orders
GROUP BY customer_id
ORDER BY total_amount DESC
LIMIT 10;
```

## 📸 Screenshots

screenshots/

* home_page.png
* generated_sql.png

## 📦 Requirements

* streamlit
* google-generativeai

## 🔮 Future Improvements

* Query Explanation
* Query Optimization
* Database Schema Upload
* SQL Error Detection
* Multi-Table Query Support
* Query Execution Dashboard

## 👩‍💻 Author

Summy Kumari

GitHub: https://github.com/summykumari567

## 📜 License

MIT License

## ⭐ Support

If you found this project useful, please give it a star on GitHub.
