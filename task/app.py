import os

from task.client import DialClient
from task.models.conversation import Conversation
from task.models.message import Message
from task.models.role import Role
from task.prompts import SYSTEM_PROMPT
from task.tools.users.create_user_tool import CreateUserTool
from task.tools.users.delete_user_tool import DeleteUserTool
from task.tools.users.get_user_by_id_tool import GetUserByIdTool
from task.tools.users.search_users_tool import SearchUsersTool
from task.tools.users.update_user_tool import UpdateUserTool
from task.tools.users.user_client import UserClient
from task.tools.web_search import WebSearchTool

DIAL_ENDPOINT = "https://ai-proxy.lab.epam.com"
API_KEY = os.getenv('DIAL_API_KEY')

def main():
    # Create UserClient
    user_client = UserClient()
    
    # Create DialClient with all tools
    tools = [
        WebSearchTool(API_KEY, DIAL_ENDPOINT),
        GetUserByIdTool(user_client),
        SearchUsersTool(user_client),
        CreateUserTool(user_client),
        UpdateUserTool(user_client),
        DeleteUserTool(user_client)
    ]
    
    dial_client = DialClient(
        endpoint=DIAL_ENDPOINT,
        deployment_name="gpt-4o",
        api_key=API_KEY,
        tools=tools
    )
    
    # Create Conversation and add system message
    conversation = Conversation()
    conversation.add_message(Message(role=Role.SYSTEM, content=SYSTEM_PROMPT))
    
    print("\n" + "="*60)
    print("User Management AI Agent")
    print("Type 'exit' to quit")
    print("="*60 + "\n")
    
    # Run interactive loop
    while True:
        user_input = input("> ").strip()
        
        if user_input.lower() == "exit":
            print("Goodbye!")
            break
        
        if not user_input:
            continue
        
        # Add user message to conversation
        conversation.add_message(Message(role=Role.USER, content=user_input))
        
        # Get completion from DIAL API
        assistant_message = dial_client.get_completion(conversation.messages)
        
        # Add assistant message to conversation
        conversation.add_message(assistant_message)
        
        # Print assistant response
        if assistant_message.content:
            print(f"\nAssistant: {assistant_message.content}\n")


if __name__ == "__main__":
    main()