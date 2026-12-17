from langchain_community.cache import InMemoryCache
from langchain_core.globals import set_llm_cache
from langchain_core.language_models.fake_chat_models import FakeListChatModel

from src.chains import stream_recommendations
from src.utils import parse_llm_json

class StableFakeModel(FakeListChatModel):
    """Fake model whose cache key does not change between calls (like ChatOpenAI)."""

    def _get_llm_string(self, stop=None, **kwargs) -> str:
        return "stable-fake-model"


INPUTS = {
    "monthly_income": 1000, "total_expenses": 700, "remaining_income": 300,
    "savings": 200, "savings_ratio": 20.0, "expense_ratio": 70.0,
    "financial_goal": "Save money", "expense_breakdown": "Food: 300\nRent: 400",
}


def test_parse_plain_json():
    assert parse_llm_json('{"risk_level": "Low"}')["risk_level"] == "Low"


def test_parse_fenced_json():
    assert parse_llm_json('```json\n{"risk_level": "High"}\n```')["risk_level"] == "High"


def test_parse_garbage_falls_back():
    assert parse_llm_json("not json")["risk_level"] == "Unknown"


def test_second_identical_request_comes_from_cache():
    set_llm_cache(InMemoryCache())
    try:
        llm = StableFakeModel(responses=["first answer", "second answer"])
        first = "".join(stream_recommendations(llm, INPUTS))
        second = "".join(stream_recommendations(llm, INPUTS))
        assert first == "first answer"
        assert second == "first answer"  # served from the cache, model not called again
    finally:
        set_llm_cache(None)
