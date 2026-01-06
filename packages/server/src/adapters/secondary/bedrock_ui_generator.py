import boto3
from strands import Agent
from strands.models.bedrock import BedrockModel

from ports import UIGeneratorPort

SYSTEM_PROMPT = """You are a UI code generator. Generate a complete, self-contained HTML file with TailwindCSS.

Rules:
- Include TailwindCSS CDN in <head>
- Use modern, clean design
- Make it responsive
- Output ONLY the HTML code, no explanations
- Use placeholder images from https://placehold.co if needed"""


class BedrockUIGenerator(UIGeneratorPort):
    """Bedrock implementation of UI generator using strands agents."""

    def __init__(self, model_id: str = "us.anthropic.claude-sonnet-4-20250514-v1:0"):
        session = boto3.Session(region_name="us-east-1")
        self.model = BedrockModel(
            boto_session=session,
            model_id=model_id,
            max_tokens=1024 * 8,
        )
        self.agent = Agent(model=self.model, system_prompt=SYSTEM_PROMPT)

    async def generate(self, prompt: str) -> str:
        """Generate UI code using strands agent."""
        result = await self.agent.invoke_async(prompt=prompt)
        content_block = result.message["content"][0]
        return content_block.get("text", "")
