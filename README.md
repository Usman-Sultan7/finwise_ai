# 📈 FinWise AI: Personal Finance Assistant

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://fin-wise-ai-3.streamlit.app/)
[![tests](https://github.com/Usman-Sultan7/finwise_ai/actions/workflows/tests.yml/badge.svg)](https://github.com/Usman-Sultan7/finwise_ai/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/Python-3.10%2B-0F2742?style=flat-square&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-0F2742?style=flat-square&logo=langchain&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-gpt--4o--mini-0F2742?style=flat-square&logo=openai&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-0F2742?style=flat-square&logo=streamlit&logoColor=white)

FinWise AI turns your monthly income, savings and expenses into a clear budget review. **Python calculates the numbers. The LLM explains them** and suggests an action plan.

> ⚠️ **Educational use only.** FinWise AI does not give investment advice, execute transactions or promise any financial outcome. Consult a qualified financial professional for decisions.

**Live demo:** https://fin-wise-ai-3.streamlit.app/ (needs your own OpenAI API key; the free app may take ~30 seconds to wake up)
**Demo video and slides:** in [`docs/`](docs/)

---

## Features

- **Bring your own API key.** A start screen asks for an OpenAI key and keeps it only in the session.
- **Monthly finance form:**
  - currency (USD, EUR, GBP or PKR), income, current monthly savings and a goal (save money, emergency fund, pay off debt, vacation, start a business, improve budgeting)
  - **10 expense categories**: housing, food, transport, utilities, education, healthcare, debt, entertainment, personal care and other
- **Deterministic calculations first.** `financial_calculator.py` computes total expenses, remaining income, the savings ratio, the expense ratio and a rule-based score in plain Python. The model receives exact numbers instead of doing arithmetic itself.
- **Streaming AI analysis.** The model streams a JSON response. You can watch the raw stream in an expander, and the app then parses it into:
  - an **AI financial health score** (0–100) with a progress bar, a risk level and a summary
  - **Spending analysis**: an observation and a recommendation for each category
  - **Action plan**: top priorities and next month's plan
  - **Recommendations**: budget strategy and savings strategy
- **Response cache.** Choose memory or SQLite in the sidebar. An identical request is answered from the cache without calling the API again. Because LangChain's cache is skipped by `.stream()`, `stream_recommendations` checks and fills the cache itself (covered by a unit test).
- **Fails safely.** If the response isn't valid JSON, `parse_llm_json` tries to extract a JSON block, then falls back to an empty, safe structure.
- **Disclaimer built into the UI.**

## How it works

```mermaid
flowchart LR
    A[Finance form] --> B[financial_calculator.py<br/>ratios in Python]
    B --> C[Prompt with JSON schema<br/>src/prompts.py]
    C --> K{Cache hit?}
    K -->|yes| E
    K -->|no| D[ChatOpenAI gpt-4o-mini<br/>streaming]
    D --> E[parse_llm_json<br/>src/utils.py]
    E --> F[Score, risk level<br/>and 3 insight tabs]
```

## Project structure

```text
finwise_ai/
├── app.py                      # Streamlit UI: API-key screen, form, dashboard
├── src/
│   ├── config.py               # goals and currency options
│   ├── financial_calculator.py # totals, ratios and a rule-based score
│   ├── prompts.py              # system prompt and JSON schema
│   ├── chains.py               # ChatOpenAI setup and cache-aware streaming
│   ├── cache_manager.py        # memory / SQLite LLM cache
│   └── utils.py                # safe JSON parsing
├── tests/                      # pytest unit tests (run by GitHub Actions)
├── docs/                       # presentation and demo video
└── requirements.txt
```

## Run it locally

```bash
git clone https://github.com/Usman-Sultan7/finwise_ai.git
cd finwise_ai
python -m venv .venv
.venv\Scripts\activate            # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Open `http://localhost:8501` and paste your OpenAI API key on the start screen.

Run the tests:

```bash
pip install pytest
pytest -q
```

## Tech stack

Python · Streamlit · LangChain (`ChatPromptTemplate`, streaming, LLM cache) · OpenAI `gpt-4o-mini` · pytest · GitHub Actions

## Next steps

- Validate the model's JSON with a Pydantic model.
- Pass the chosen currency to the model so its advice uses it too.
- Add a chart of the expense split.

## Author

**Usman Sultan**, Python & Generative AI Developer
[LinkedIn](https://www.linkedin.com/in/usman-sultan-b16a53356/) · [Portfolio](https://usman-sultan7.github.io/) · [GitHub](https://github.com/Usman-Sultan7)
