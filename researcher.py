from brain import get_llm_response

def run_researcher(transcript, openai_key):
    prompt = f"""
    You are an Academic Research Agent.
    Task: Analyze this transcript and identify the 3 most complex technical concepts.
    For each concept, provide a definition and cite a relevant IEEE or industrial standard.
    
    Transcript: {transcript}
    """
    return get_llm_response(prompt, openai_key)
