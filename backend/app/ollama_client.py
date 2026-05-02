import ollama

class AIAnalyzer:
    def __init__(self, model="gemma:7b"): # Defaulting to gemma:7b or similar
        self.model = model

    async def analyze_description(self, description):
        prompt = f"""
        Analyze the following real estate property description and extract key features.
        Return a JSON object with the following fields:
        - renovated: boolean
        - fixer_upper: boolean
        - quiet_neighborhood: boolean
        - high_end_finishes: boolean
        - summary: string (concise 1-sentence summary)

        Description:
        {description}
        """
        response = ollama.chat(model=self.model, messages=[
            {'role': 'user', 'content': prompt}
        ])
        return response['message']['content']
