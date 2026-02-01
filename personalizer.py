from brain import get_llm_response

def run_personalizer(research_data, transcript, openai_key):
    prompt = f"""
    You are a Pedagogical Agent. Create two distinct versions of study notes in Markdown format.
    
    1. **Foundation Track**: Simple analogies, clear steps, for beginners.
    2. **Advanced Track**: Technical rigor, formulas, and edge cases for experts.
    
    Base your notes on this transcript and the research data:
    Transcript: {transcript}
    Research Data: {research_data}
    """
    return get_llm_response(prompt, openai_key)
