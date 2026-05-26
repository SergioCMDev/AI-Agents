from typing import Any
from azure.ai.projects import AIProjectClient


class ChatSession:
	def __init__(self, project_client: AIProjectClient, agent_id: str):
		self.messages = []
		self.project_client = project_client
		self.openai_client = project_client.get_openai_client()
		self.agent_id = agent_id
		self.conversation = self.openai_client.conversations.create()

	def chat(self, message: str) -> Any:
		self.messages.append({"role": "user", "content": message})
		response = self.openai_client.responses.create(
			extra_body={
				"agent_reference": {
				"name": self.agent_id,
				"type": "agent_reference"
				}
			},
			input=self.messages)
		answer = response.output_text
		self.messages.append({"role": "assistant", "content": answer})
		return response

