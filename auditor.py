from brain import get_llm_response

def run_auditor(generated_notes, original_transcript, openai_key):
    prompt = f"""
    You are an AI Governance & Compliance Auditor.
    Task: Compare the 'Generated Notes' against the 'Original Transcript'.
    
    Rules:
    1. Flag any 'Technical Drift' (facts in notes that are NOT in the transcript).
    2. Check for Hallucinations.
    3. Output a TRUST SCORE (0-100%).
    4. If Score < 95%, list specific errors.
    
    Original Transcript: {original_transcript}
    Generated Notes: {generated_notes}
    """
    return get_llm_response(prompt, openai_key)
