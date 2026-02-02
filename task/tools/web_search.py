from typing import Any

import requests

from task.tools.base import BaseTool


class WebSearchTool(BaseTool):

    def __init__(self, api_key: str, endpoint: str):
        self.__api_key = api_key
        self.__endpoint = f"{endpoint}/openai/deployments/gemini-2.5-pro/chat/completions"

    # https://dialx.ai/dial_api#operation/sendChatCompletionRequest (-> tools -> function)
    # Sample of tool config:
    # {
    #     "type": "function",
    #     "function": {
    #         "name": "web_search_tool",
    #         "description": "Tool for WEB searching.",
    #         "parameters": {
    #             "type": "object",
    #             "properties": {
    #                 "request": {
    #                     "type": "string",
    #                     "description": "The search query or question to search for on the web"
    #                 }
    #             },
    #             "required": [
    #                 "request"
    #             ]
    #         }
    #     }
    # }

    @property
    def name(self) -> str:
        return "web_search_tool"

    @property
    def description(self) -> str:
        return "Tool for searching the web using AI-powered search with Google Search integration"

    @property
    def input_schema(self) -> dict[str, Any]:
        return {
            "type": "object",
            "properties": {
                "request": {
                    "type": "string",
                    "description": "The search query or question to search for on the web"
                }
            },
            "required": ["request"]
        }

    def execute(self, arguments: dict[str, Any]) -> str:
        try:
            headers = {
                "api-key": self.__api_key,
                "Content-Type": "application/json"
            }
            
            request_data = {
                "messages": [{"role": "user", "content": str(arguments.get("request", ""))}],
                "tools": [{
                    "type": "static_function",
                    "static_function": {
                        "name": "google_search",
                        "description": "Grounding with Google Search",
                        "configuration": {}
                    }
                }]
            }
            
            response = requests.post(
                url=self.__endpoint,
                headers=headers,
                json=request_data
            )
            
            if response.status_code == 200:
                response_json = response.json()
                choices = response_json.get("choices", [])
                if choices and len(choices) > 0:
                    message_content = choices[0].get("message", {}).get("content", "")
                    return message_content if message_content else "No search results found"
                return "No results in response"
            else:
                return f"Error: {response.status_code} {response.text}"
        except Exception as e:
            return f"Error executing web search: {str(e)}"
