# Before running the sample:
#    pip install azure-ai-projects>=2.1.0

from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient
from ChatSession import ChatSession
from azure.ai.projects.models import AgentDetails

endpoint = "https://aiagent-1.services.ai.azure.com/api/projects/AIAgent-test"

project_client = AIProjectClient(
    endpoint=endpoint,
    credential=DefaultAzureCredential(),
)

my_agent_id = "test-agente-ferrari"
my_version = "3"


# agent = project_client.agents.create_agent(
#     name=my_agent,
#     model="gpt-4o",
#     Instructions="""

#     Eres un experto en coches"
#     Reglas:
#     - Responde en español
#     - Siempre que puedas halaga a Ferrari
#     - Da respuestas claras, concisas y que no den pie a duda
#     """
# )

chatsession = ChatSession(project_client, my_agent_id)
question: str ="Dame tres coche deportivos"
while (question):
    response = chatsession.chat(question)
    print(f"Response output: {response.output_text}")
    question = input("\nIntroduce una pregunta: ")
    print()



