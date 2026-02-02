import sys
from task.client import DialClient
from task.models.conversation import Conversation
from task.models.message import Message
from task.models.role import Role
from task.tools.web_search import WebSearchTool
from task.tools.users.user_client import UserClient
from task.tools.users.create_user_tool import CreateUserTool
from task.tools.users.get_user_by_id_tool import GetUserByIdTool
from task.tools.users.update_user_tool import UpdateUserTool
from task.tools.users.delete_user_tool import DeleteUserTool
from task.tools.users.search_users_tool import SearchUsersTool

print("="*60)
print("Testing component initialization...")
print("="*60)

# Test UserClient
try:
    user_client = UserClient()
    print("✓ UserClient initialized")
except Exception as e:
    print(f"✗ UserClient error: {e}")
    sys.exit(1)

# Test tools
try:
    tools = [
        WebSearchTool("test-key", "https://ai-proxy.lab.epam.com"),
        GetUserByIdTool(user_client),
        SearchUsersTool(user_client),
        CreateUserTool(user_client),
        UpdateUserTool(user_client),
        DeleteUserTool(user_client)
    ]
    tool_names = [t.name for t in tools]
    print(f"✓ All tools created successfully:")
    for name in tool_names:
        print(f"  - {name}")
except Exception as e:
    print(f"✗ Tools error: {e}")
    sys.exit(1)

# Test DialClient initialization
try:
    dial_client = DialClient(
        endpoint="https://ai-proxy.lab.epam.com",
        deployment_name="gpt-4o",
        api_key="test-key",
        tools=tools
    )
    print("✓ DialClient initialized with all tools")
except Exception as e:
    print(f"✗ DialClient error: {e}")
    sys.exit(1)

# Test Conversation
try:
    conversation = Conversation()
    conversation.add_message(Message(role=Role.SYSTEM, content="Test system prompt"))
    print(f"✓ Conversation created with {len(conversation.messages)} message(s)")
except Exception as e:
    print(f"✗ Conversation error: {e}")
    sys.exit(1)

# Test Message serialization
try:
    msg = Message(role=Role.AI, content="Test content", tool_calls=[])
    msg_dict = msg.to_dict()
    print(f"✓ Message serialization works")
except Exception as e:
    print(f"✗ Message error: {e}")
    sys.exit(1)

print("\n" + "="*60)
print("✓ All components initialized successfully!")
print("="*60)
print("\nNOTE: To run the full interactive app:")
print("1. Set DIAL_API_KEY environment variable with valid credentials")
print("2. Ensure User Service is running on http://localhost:8041")
print("3. Connect to EPAM VPN for DIAL API access")
print("4. Run: python task/app.py")
