import os

from azure.identity.aio import DefaultAzureCredential
from dotenv import load_dotenv

from agent_framework.azure import AzureAIClient
from azure.ai.agentserver.agentframework import from_agent_framework

load_dotenv(override=False)


async def main():
    credential = DefaultAzureCredential()

    async with AzureAIClient(
        project_endpoint=os.getenv("AZURE_AI_PROJECT_ENDPOINT"),
        model_deployment_name=os.getenv("AZURE_OPENAI_CHAT_DEPLOYMENT_NAME"),
        credential=credential,
    ).as_agent(
        name="Assistant",
        instructions="You are a helpful assistant. Answer questions concisely and accurately.",
    ) as agent:
        await from_agent_framework(agent).run_async()


if __name__ == "__main__":
    import asyncio

    asyncio.run(main())
