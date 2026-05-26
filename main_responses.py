# Before running the sample:
#    pip install azure-ai-projects>=2.1.0

from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient
from ChatSession import ChatSession

endpoint = "https://aiagent-1.services.ai.azure.com/api/projects/AIAgent-test"

project_client = AIProjectClient(
    endpoint=endpoint,
    credential=DefaultAzureCredential(),
)

my_agent = "test-agent-1"
my_version = "3"


openai_client = project_client.get_openai_client()

conversation = openai_client.conversations.create()

question: str = "Que modelo estas usando?"
while (question):
# Reference the agent to get a response
    response = openai_client.responses.create(
        model="gpt-4.1-mini",
        conversation= conversation.id,
        input=[{"role": "user", "content": question}],
        extra_body={"agent_reference": {"name": my_agent, "version": my_version, "type": "agent_reference"}},
    )

    print(f"Response output: {response.output_text}")
    question = input("\nIntroduce una pregunta: ")
    print()



