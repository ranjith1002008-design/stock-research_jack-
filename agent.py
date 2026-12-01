
from openai import OpenAI
from config import get_provider_config, get_api_key


def create_client(provider):
    config = get_provider_config(provider)
    api_key = get_api_key(provider)

    if provider == "Ollama":
        api_key = "ollama"

    if not api_key:
        raise ValueError(
            f"API key missing for {provider}. "
            "Configure it in your environment variables."
        )

    return OpenAI(
        api_key=api_key,
        base_url=config.get("base_url")
    )


def run_agent(
    provider,
    model,
    role,
    task,
    context,
    temperature=0.3
):
    client = create_client(provider)

    system_prompt = f"""
You are an AI research agent working as a {role}.

Your responsibilities:
- Analyze the information given to you.
- Be objective and evidence-based.
- Never invent financial data, news, facts or citations.
- Clearly distinguish facts from assumptions.
- Mention limitations when information is missing.
- Do not make personalized investment recommendations.

Your task:
{task}
"""

    user_prompt = f"""
RESEARCH CONTEXT:

{context}

Analyze the context according to your assigned role.
"""

    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=temperature
    )

    return response.choices[0].message.content
