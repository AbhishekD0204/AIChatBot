from fastapi import APIRouter, HTTPException, status
from typing import Dict, List
from app.models import ChatRequest, ChatResponse, ErrorResponse, ChatMessage
from app.services import AIService

router = APIRouter()

chat_history: Dict[str, List[Dict[str, str]]] = {}

ai_service = None

def get_ai_service():
    """Get or initialize the AI service."""
    global ai_service
    if ai_service is None:
        try:
            ai_service = AIService()
        except ValueError as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"AI Service configuration error: {str(e)}"
            )
    return ai_service

@router.post("/chat", response_model=ChatResponse, responses={
    400: {"model": ErrorResponse, "description": "Bad Request"},
    500: {"model": ErrorResponse, "description": "Internal Server Error"}
})
async def chat(request: ChatRequest):
    """
    Process a chat message and return an AI-generated response.
    
    This endpoint:
    1. Validates the incoming message
    2. Retrieves or initializes the session's chat history
    3. Sends the conversation to the configured AI provider
    4. Returns the AI's response and updates the chat history
    
    Args:
        request: ChatRequest containing the user message and optional session_id
        
    Returns:
        ChatResponse with the AI's response, session_id, and message count
        
    Raises:
        HTTPException: For validation errors or AI service failures
    """
    if not request.message or not request.message.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Message cannot be empty"
        )
    
    session_id = request.session_id or "default"
    
    if session_id not in chat_history:
        chat_history[session_id] = []
    
    chat_history[session_id].append({
        "role": "user",
        "content": request.message
    })
    
    try:
        service = get_ai_service()
        ai_response = await service.get_chat_response(chat_history[session_id])
        
        chat_history[session_id].append({
            "role": "assistant",
            "content": ai_response
        })
        
        return ChatResponse(
            response=ai_response,
            session_id=session_id,
            message_count=len(chat_history[session_id])
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

@router.get("/history/{session_id}")
async def get_history(session_id: str):
    """
    Retrieve the chat history for a specific session.
    
    Args:
        session_id: The session identifier
        
    Returns:
        Dictionary with session_id and list of messages
    """
    if session_id not in chat_history:
        return {
            "session_id": session_id,
            "messages": []
        }
    
    return {
        "session_id": session_id,
        "messages": chat_history[session_id]
    }

@router.delete("/history/{session_id}")
async def clear_history(session_id: str):
    """
    Clear the chat history for a specific session.
    
    Args:
        session_id: The session identifier
        
    Returns:
        Confirmation message
    """
    if session_id in chat_history:
        del chat_history[session_id]
        return {"message": f"Chat history cleared for session: {session_id}"}
    
    return {"message": f"No history found for session: {session_id}"}
