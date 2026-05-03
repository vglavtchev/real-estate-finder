import ollama
import json

class AIAnalyzer:
    def __init__(self, model="gemma4:latest"): # Using Gemma 2 as it is better at JSON
        self.model = model

    async def analyze_description(self, description):
        if not description:
            return None
            
        prompt = f"""
        Analyze the following real estate property description and extract key features.
        You MUST return ONLY a valid JSON object. No other text.
        JSON format:
        {{
            "renovated": boolean,
            "fixer_upper": boolean,
            "quiet_neighborhood": boolean,
            "high_end_finishes": boolean,
            "summary": "1-sentence summary"
        }}

        Description:
        {description}
        """
        try:
            response = ollama.chat(model=self.model, messages=[
                {'role': 'user', 'content': prompt}
            ])
            content = response['message']['content']
            # Try to find JSON block if model includes conversational text
            if "```json" in content:
                content = content.split("```json")[1].split("```")[0]
            elif "{" in content:
                content = content[content.find("{"):content.rfind("}")+1]
                
            return json.loads(content)
        except Exception as e:
            print(f"AI Analysis Error: {e}")
            return {"error": str(e)}
