from langchain_core.globals import get_llm_cache
from langchain_core.messages import AIMessage
from langchain_core.outputs import ChatGeneration
from langchain_openai import ChatOpenAI

from src.prompts import finwise_prompt, JSON_SCHEMA


def get_llm(api_key: str):
    """Initializes and returns the ChatOpenAI model with the user's own key."""
    return ChatOpenAI(
        temperature=0.2,
        model_name="gpt-4o-mini",
        api_key=api_key,
        streaming=True,
    )


def stream_recommendations(llm, inputs: dict):
    """
    Streams the raw LLM output chunk by chunk (llm.stream()).

    LangChain's LLM cache is not used by .stream(), so this function checks
    and fills the cache itself: an identical request is answered from the
    cache (memory or SQLite) without calling the OpenAI API again.
    """
    messages = finwise_prompt.format_messages(json_schema=JSON_SCHEMA, **inputs)

    cache = get_llm_cache()
    # Key = the exact prompt text + the model settings (never includes the API key)
    prompt_key = "\n".join(f"{m.type}: {m.content}" for m in messages)
    llm_key = llm._get_llm_string()

    if cache is not None:
        cached = cache.lookup(prompt_key, llm_key)
        if cached:
            yield cached[0].text
            return

    parts = []
    for chunk in llm.stream(messages):
        if chunk.content:
            parts.append(chunk.content)
            yield chunk.content

    if cache is not None and parts:
        cache.update(prompt_key, llm_key, [ChatGeneration(message=AIMessage(content="".join(parts)))])
