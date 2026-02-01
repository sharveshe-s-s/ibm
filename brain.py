from openai import OpenAI

def get_llm_response(prompt_text, api_key):
    try:
        client = OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model="gpt-4o",  # or "gpt-3.5-turbo" if you want to save money
            messages=[
                {"role": "system", "content": "You are a specialized AI agent for an IBM watsonx education platform."},
                {"role": "user", "content": prompt_text}
            ],
            temperature=0.3, # Low temperature for factual accuracy
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"❌ Brain Error: {str(e)}"
