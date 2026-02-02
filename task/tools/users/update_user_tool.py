from typing import Any

from task.tools.users.base import BaseUserServiceTool
from task.tools.users.models.user_info import UserUpdate


class UpdateUserTool(BaseUserServiceTool):

    @property
    def name(self) -> str:
        return "update_user"

    @property
    def description(self) -> str:
        return "Update an existing user's information with new or modified details"

    @property
    def input_schema(self) -> dict[str, Any]:
        user_update_schema = UserUpdate.model_json_schema()
        return {
            "type": "object",
            "properties": {
                "id": {
                    "type": "number",
                    "description": "User ID that should be updated"
                },
                "new_info": user_update_schema
            },
            "required": ["id", "new_info"]
        }

    def execute(self, arguments: dict[str, Any]) -> str:
        try:
            user_id = int(arguments.get("id", 0))
            new_info_data = arguments.get("new_info", {})
            new_info = UserUpdate.model_validate(new_info_data)
            result = self._user_client.update_user(user_id, new_info)
            return result
        except Exception as e:
            return f"Error while updating user: {str(e)}"
