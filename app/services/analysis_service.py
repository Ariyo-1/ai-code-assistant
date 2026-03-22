from app.services.openai_service import OpenAIService

class AnalysisService:
    def __init__(self):
        self.ai = OpenAIService()

    async def explain_code(self, code: str):
        prompt = f'''
Explain the following code clearly.
Then list:
1. Issues
2. Improvements
3. Performance suggestions

Code:
{code}
'''
        return await self.ai.analyze(prompt)

    async def refactor_code(self, code: str):
        prompt = f"Refactor this code for readability and performance:\n{code}"
        return await self.ai.analyze(prompt)
