
from agent import run_agent


def run_research_team(provider, model, company_data):

    company_name = company_data.get("company_name", "Unknown Company")
    ticker = company_data.get("ticker", "Unknown")
    context = str(company_data)

    agents = [
        {
            "name": "Financial Analyst",
            "task": (
                "Analyze the company's financial metrics, "
                "revenue, profitability, valuation, growth, "
                "and financial trends. Explain strengths and weaknesses."
            ),
        },
        {
            "name": "News Researcher",
            "task": (
                "Analyze the available company news. Identify "
                "important developments, positive news, negative news, "
                "and possible implications. Do not invent news."
            ),
        },
        {
            "name": "Risk Analyst",
            "task": (
                "Identify business risks, financial risks, competition, "
                "industry risks, uncertainties, and potential weaknesses."
            ),
        },
        {
            "name": "Data Verifier",
            "task": (
                "Check the supplied information for missing data, "
                "inconsistencies, outdated information, questionable "
                "assumptions, and limitations. Do not pretend to "
                "independently verify sources you cannot access."
            ),
        },
    ]

    results = {}

    for agent_info in agents:
        agent_name = agent_info["name"]

        results[agent_name] = run_agent(
            provider=provider,
            model=model,
            role=agent_name,
            task=agent_info["task"],
            context=context,
            temperature=0.2
        )

    # Final report writer
    combined_context = "\n\n".join(
        f"### {name}\n{result}"
        for name, result in results.items()
    )

    final_report = run_agent(
        provider=provider,
        model=model,
        role="Senior Research Report Writer",
        task=f"""
Create a comprehensive research report about
{company_name} ({ticker}).

Organize the report into these sections:

1. Company Overview
2. Financial Analysis
3. News & Developments
4. Business Strengths
5. Risks & Weaknesses
6. Data Quality & Limitations
7. Overall Research Summary

Use the findings from the other agents.
Do not invent facts, numbers, news or citations.
This is educational research, not investment advice.
""",
        context=combined_context,
        temperature=0.3
    )

    results["Final Report"] = final_report

    return results
