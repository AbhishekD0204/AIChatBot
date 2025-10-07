from pydantic import BaseModel, Field
from typing import List, Optional

class ChatMessage(BaseModel):
    """
    Represents a single chat message.
    
    Attributes:
        role: Who sent the message ('user' or 'assistant')
        content: The actual message text
    """
    role: str = Field(..., description="Message role: 'user' or 'assistant'")
    content: str = Field(..., description="Message content")

class ChatRequest(BaseModel):
    """
    Request schema for the chat endpoint.
    
    Attributes:
        message: The user's message text
        session_id: Optional session identifier for maintaining chat history
    """
    message: str = Field(..., min_length=1, description="User's message (cannot be empty)")
    session_id: Optional[str] = Field(default="default", description="Session ID for chat history")

class ChatResponse(BaseModel):
    """
    Response schema for the chat endpoint.
    
    Attributes:
        response: The AI's response text
        session_id: The session identifier used
        message_count: Total number of messages in this session
    """
    response: str = Field(..., description="AI-generated response")
    session_id: str = Field(..., description="Session ID")
    message_count: int = Field(..., description="Total messages in this session")

class ErrorResponse(BaseModel):
    """
    Error response schema.
    
    Attributes:
        error: Error message description
        detail: Optional detailed error information
    """
    error: str = Field(..., description="Error message")
    detail: Optional[str] = Field(default=None, description="Detailed error information")
