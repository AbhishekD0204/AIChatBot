import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, AsyncMock
import os

os.environ["AI_PROVIDER"] = "openai"
os.environ["OPENAI_API_KEY"] = "test-key-123"

from app.main import app

client = TestClient(app)

class TestChatRoutes:
    """Test suite for chat API endpoints."""
    
    def test_home_page(self):
        """Test that the home page loads successfully."""
        response = client.get("/")
        assert response.status_code == 200
        assert "AI Chatbot" in response.text
    
    def test_health_check(self):
        """Test the health check endpoint."""
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert "status" in data
        assert data["status"] == "healthy"
        assert "provider" in data
    
    @patch('app.services.AIService.get_chat_response')
    async def test_chat_endpoint_success(self, mock_get_response):
        """Test successful chat interaction."""
        mock_get_response.return_value = "This is a test response from the AI."
        
        response = client.post(
            "/api/chat",
            json={
                "message": "Hello, AI!",
                "session_id": "test_session"
            }
        )
        
        assert response.status_code == 200
        data = response.json()
        assert "response" in data
        assert "session_id" in data
        assert data["session_id"] == "test_session"
        assert "message_count" in data
    
    def test_chat_endpoint_empty_message(self):
        """Test that empty messages are rejected."""
        response = client.post(
            "/api/chat",
            json={
                "message": "",
                "session_id": "test_session"
            }
        )
        
        assert response.status_code == 400
        data = response.json()
        assert "detail" in data
    
    def test_chat_endpoint_missing_message(self):
        """Test that requests without a message field are rejected."""
        response = client.post(
            "/api/chat",
            json={
                "session_id": "test_session"
            }
        )
        
        assert response.status_code == 422
    
    def test_get_history_endpoint(self):
        """Test retrieving chat history."""
        response = client.get("/api/history/test_session")
        assert response.status_code == 200
        data = response.json()
        assert "session_id" in data
        assert "messages" in data
        assert isinstance(data["messages"], list)
    
    def test_clear_history_endpoint(self):
        """Test clearing chat history."""
        response = client.delete("/api/history/test_session")
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
    
    def test_api_documentation(self):
        """Test that API documentation is accessible."""
        response = client.get("/docs")
        assert response.status_code == 200
        
        response = client.get("/openapi.json")
        assert response.status_code == 200
        data = response.json()
        assert "openapi" in data
        assert "info" in data
        assert data["info"]["title"] == "AI Chatbot API"

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
