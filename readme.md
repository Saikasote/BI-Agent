# 📊 AI BI Agent

An enterprise-grade Business Intelligence Agent powered by Large Language Models (LLMs), PostgreSQL, LangChain, and Ollama that enables users to interact with business data using natural language.

Instead of writing SQL queries, business users can ask questions such as:

- Which region generated the highest revenue?
- What are the top-selling products?
- Which customers contribute the most revenue?
- What is the monthly sales trend?

The agent automatically converts natural language into SQL, executes queries against the data warehouse, and returns business-friendly insights.

---

# 🚀 Features

### Natural Language Analytics

Ask business questions in plain English without SQL knowledge.

### Intelligent SQL Generation

Uses Llama 3.2 through Ollama and LangChain SQL Agent to generate optimized SQL queries.

### Enterprise Data Warehouse Support

Works directly with PostgreSQL schemas and structured business data.

### Business-Friendly Responses

Returns insights in natural language rather than exposing raw SQL queries.

### Secure Schema-Constrained Access

Restricts the agent to approved database schemas and tables.

### Interactive Chat Interface

Built with Streamlit for real-time conversational analytics.

### Deterministic Query Execution

Temperature set to `0` to ensure consistent SQL generation.

### Reduced Hallucinations

Custom prompt engineering enforces:

- Schema discipline
- Correct joins
- Revenue calculations
- Professional analyst-style responses

---

# 🏗️ Architecture

```text
┌────────────────────┐
│   Business User    │
└─────────┬──────────┘
          │
          ▼
┌────────────────────┐
│ Streamlit Chat UI  │
└─────────┬──────────┘
          │
          ▼
┌────────────────────┐
│ LangChain SQLAgent │
└─────────┬──────────┘
          │
          ▼
┌────────────────────┐
│   Llama 3.2 LLM    │
│    via Ollama      │
└─────────┬──────────┘
          │
          ▼
┌────────────────────┐
│ PostgreSQL Data WH │
└────────────────────┘
```

---

# 📂 Project Structure

```text
bi-agent/
│
├── agent.py
├── app.py
├── db_connector.py
├── .env
├── pyproject.toml
└── README.md

```

---

# 🛠️ Tech Stack

| Layer                  | Technology    |
| ---------------------- | ------------- |
| LLM                    | Llama 3.2     |
| LLM Runtime            | Ollama        |
| Agent Framework        | LangChain     |
| Database               | PostgreSQL    |
| ORM/Connector          | SQLAlchemy    |
| Driver                 | Psycopg2      |
| Frontend               | Streamlit     |
| Environment Management | Python Dotenv |
| Language               | Python 3.13   |

---

# 📊 Database Schema

### customers

| Column        |
| ------------- |
| customer_id   |
| customer_name |
| region        |

### products

| Column       |
| ------------ |
| product_id   |
| product_name |
| price        |

### orders

| Column      |
| ----------- |
| order_id    |
| customer_id |
| product_id  |
| quantity    |
| order_date  |

---

# 💰 Revenue Formula

The agent uses a standardized business metric:

```sql
SUM(orders.quantity * products.price)
```

Revenue is calculated dynamically during query execution.

---

# 🔒 Prompt Engineering Strategy

The project includes a custom enterprise-grade system prompt that enforces:

### Schema Discipline

```sql
bi_data.orders
bi_data.customers
bi_data.products
```

### Approved Joins

```sql
orders.customer_id = customers.customer_id

orders.product_id = products.product_id
```

### Business Rules

- No SQL exposure
- No chain-of-thought exposure
- No tool logs
- Business-friendly responses
- Automatic aggregation handling

This significantly reduces hallucinations and improves reliability.

---

## ⚡ Installation

### 1. Clone Repository

```bash
git clone https://github.com/yourusername/bi-agent.git

cd bi-agent
```

---

### 2. Install UV

If UV is not installed:

```bash
pip install uv
```

or

```bash
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Verify installation:

```bash
uv --version
```

---

### 3. Create Virtual Environment

```bash
uv venv
```

Activate the environment:

#### Windows

```bash
.venv\Scripts\activate
```

#### Linux / macOS

```bash
source .venv/bin/activate
```

---

### 4. Install Project Dependencies

Since this project uses `pyproject.toml`:

```bash
uv sync
```

This automatically creates a reproducible environment and installs all required dependencies.

---

### 5. Install and Run Ollama

Download Ollama:

https://ollama.com/download

Pull the LLM model:

```bash
ollama pull llama3.2
```

Verify installation:

```bash
ollama list
```

Start Ollama service if not already running:

```bash
ollama serve
```

---

### 6. Configure Environment Variables

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql+psycopg2://agent_app_user:password@localhost:5432/bi_agent_db
```

---

### 7. Setup PostgreSQL Database

Create the database:

```sql
CREATE DATABASE bi_agent_db;
```

Ensure the following schema exists:

```sql
bi_data
```

Required tables:

- customers
- products
- orders

---

### 8. Launch the Application

```bash
uv run app.py
```

Application URL:

```text
http://localhost:8501
```

---

# 💬 Example Queries

### Revenue Analysis

```text
Which region has the highest revenue?
```

### Customer Analysis

```text
Who are the top 10 customers by revenue?
```

### Product Analysis

```text
Which products generate the most revenue?
```

### Trend Analysis

```text
Show monthly revenue trends.
```

### Operational Insights

```text
How many orders were placed last month?
```

---

# 🎯 Use Cases

### Executive Dashboards

Enable leadership teams to query business data conversationally.

### Self-Service Analytics

Reduce dependency on data analysts.

### Sales Performance Monitoring

Track revenue, customers, and product performance.

### BI Assistant

Serve as an AI-powered layer on top of traditional data warehouses.

### Internal Data Copilot

Provide natural language access to enterprise databases.

---

# 🔍 Current Limitations

- Supports structured relational databases only.
- Optimized for PostgreSQL.
- Requires schema-specific prompt tuning.
- No role-based access control (RBAC) yet.
- No visualization generation yet.

---

# 🚧 Future Enhancements

- Multi-database support (MySQL, SQL Server, Snowflake)
- Dynamic schema discovery
- Chart generation using Plotly
- LangGraph workflow orchestration
- Memory-enabled conversations
- Role-based access control
- Query caching
- Dashboard export functionality
- KPI monitoring agents

---

# 📈 Business Impact

Organizations often face a bottleneck where business users rely on analysts for simple data questions.

This project bridges that gap by enabling:

- Faster decision making
- Reduced reporting turnaround time
- Improved accessibility to business data
- Lower operational dependency on technical teams

---

# 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a feature branch
3. Commit changes
4. Open a pull request

---

# 📜 License

This project is licensed under the MIT License.

---

# 👨‍💻 Author

**Sairaj Kasote**

AI Engineer | Data Analytics Enthusiast | Full Stack Developer

If you found this project useful, consider giving it a ⭐ on GitHub.
