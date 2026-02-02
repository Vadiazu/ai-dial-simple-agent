from typing import Any

from task.tools.users.base import BaseUserServiceTool


class SearchUsersTool(BaseUserServiceTool):

    @property
    def name(self) -> str:
        return "search_users"

    @property
    def description(self) -> str:
        return "Search for users by name, surname, email, or gender criteria"

    @property
    def input_schema(self) -> dict[str, Any]:
        return {
            "type": "object",
            "properties": {
                "name": {
                    "type": "string",
                    "description": "User first name to search for"
                },
                "surname": {
                    "type": "string",
                    "description": "User last name to search for"
                },
                "email": {
                    "type": "string",
                    "description": "User email to search for"
                },
                "gender": {
                    "type": "string",
                    "description": "User gender to filter by"
                }
            },
            "required": []
        }

    def execute(self, arguments: dict[str, Any]) -> str:
        try:
            result = self._user_client.search_users(**arguments)
            return result
        except Exception as e:
            return f"Error while searching users: {str(e)}"
