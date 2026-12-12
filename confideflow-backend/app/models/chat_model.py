from pydantic import BaseModel

class UserChatModel(BaseModel):
    chat_input: str

