
# 📊 Stock Research AI

An educational AI-powered company research dashboard featuring
multiple AI research agents, financial data, company metrics,
historical charts, and configurable AI providers.

## Features

- Interactive Streamlit dashboard
- Company ticker search
- Financial metrics and company overview
- Historical stock-price charts
- Company news
- Multi-agent research workflow
- AI-generated research reports
- Multiple AI providers
- Configurable models

## AI Research Team

| Agent | Responsibility |
|---|---|
| Financial Analyst | Analyzes financial metrics and trends |
| News Researcher | Analyzes company news |
| Risk Analyst | Identifies risks and uncertainties |
| Data Verifier | Checks data quality and limitations |
| Report Writer | Combines findings into a final report |

Agents work sequentially. Their findings are passed to
the final report writer to generate a combined report.

## AI Providers

| Provider | Default Model |
|---|---|
| Groq | llama-3.3-70b-versatile |
| OpenAI | gpt-4o-mini |
| Gemini | gemini-2.0-flash |
| OpenRouter | Meta Llama |
| Ollama | llama3.1 |

Model IDs can be configured.

Provider access, model availability, and pricing may change.

## Technology Stack

- Python
- Streamlit
- Pandas
- Plotly
- yfinance
- OpenAI-compatible API
- python-dotenv

## Project Structure

```text
stock-research-ai/
├── app.py
├── stock_data.py
├── config.py
├── agent.py
├── research_team.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/stock-research-ai.git
cd stock-research-ai
```

Replace YOUR_USERNAME with your GitHub username.

### 2. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure API keys

Create a `.env` file in the project directory.

Example:

```env
GROQ_API_KEY=your_api_key
OPENAI_API_KEY=
GEMINI_API_KEY=
OPENROUTER_API_KEY=
```

Never upload your `.env` file to GitHub.

### 4. Run the dashboard

```bash
streamlit run app.py
```

## Research Workflow

1. Enter a company ticker.
2. Collect company information and financial data.
3. Select an AI provider and model.
4. Run the research team.
5. Review each agent's analysis.
6. Read the final combined report.

## Limitations

- Financial information may be incomplete or delayed.
- AI outputs may contain errors.
- Company news coverage may be limited.
- Data is not independently audited by the AI.
- This project is intended for education and research.

## Disclaimer

This project is for educational and informational purposes only.
It does not constitute financial advice or a recommendation to
buy, sell, or hold any security.

Always independently verify financial information.

## Author

Created as an educational AI-agent and financial-data project.
