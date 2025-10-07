import os
from typing import List, Dict, Any, Union, cast
from openai import OpenAI
from anthropic import Anthropic
try:
    import google.generativeai as genai
except ImportError:
    genai = None  # type: ignore

class AIService:
    """
    Unified AI service that supports multiple providers.
    Supports: OpenAI, Anthropic (Claude), and Google (Gemini)
    
    The provider is selected via the AI_PROVIDER environment variable.
    """
    
    def __init__(self):
        """Initialize the AI service based on configured provider."""
        self.provider = os.getenv("AI_PROVIDER", "openai").lower()
        self.model = os.getenv("AI_MODEL", self._get_default_model())
        self.client: Union[OpenAI, Anthropic, Any] = None
        
        if self.provider == "openai":
            api_key = os.getenv("OPENAI_API_KEY")
            if not api_key:
                raise ValueError("OPENAI_API_KEY not found in environment variables")
            self.client = OpenAI(api_key=api_key)
            
        elif self.provider == "claude" or self.provider == "anthropic":
            api_key = os.getenv("ANTHROPIC_API_KEY")
            if not api_key:
                raise ValueError("ANTHROPIC_API_KEY not found in environment variables")
            self.client = Anthropic(api_key=api_key)
            
        elif self.provider == "gemini" or self.provider == "google":
            if genai is None:
                raise ValueError("google-generativeai package not installed")
            api_key = os.getenv("GEMINI_API_KEY")
            if not api_key:
                raise ValueError("GEMINI_API_KEY not found in environment variables")
            genai.configure(api_key=api_key)  # type: ignore
            self.client = genai.GenerativeModel(self.model)  # type: ignore
            
        else:
            raise ValueError(f"Unsupported AI provider: {self.provider}")
    
    def _get_default_model(self) -> str:
        """Get the default model for the configured provider."""
        defaults = {
            "openai": "gpt-4o-mini",
            "claude": "claude-3-5-sonnet-20241022",
            "anthropic": "claude-3-5-sonnet-20241022",
            "gemini": "gemini-1.5-flash",
            "google": "gemini-1.5-flash"
        }
        return defaults.get(self.provider, "gpt-4o-mini")
    
    async def get_chat_response(self, messages: List[Dict[str, str]]) -> str:
        """
        Get a response from the AI model based on the conversation history.
        
        Args:
            messages: List of message dictionaries with 'role' and 'content' keys
            
        Returns:
            The AI-generated response text
            
        Raises:
            Exception: If the API call fails
        """
        try:
            if self.provider == "openai":
                return await self._get_openai_response(messages)
            elif self.provider in ["claude", "anthropic"]:
                return await self._get_claude_response(messages)
            elif self.provider in ["gemini", "google"]:
                return await self._get_gemini_response(messages)
            else:
                raise ValueError(f"Unsupported provider: {self.provider}")
        except Exception as e:
            raise Exception(f"AI API Error ({self.provider}): {str(e)}")
    
    async def _get_openai_response(self, messages: List[Dict[str, str]]) -> str:
        """Get response from OpenAI API."""
        client = cast(OpenAI, self.client)
        response = client.chat.completions.create(
            model=self.model,
            messages=messages,  # type: ignore
            temperature=0.7,
            max_tokens=1000
        )
        return response.choices[0].message.content or ""
    
    async def _get_claude_response(self, messages: List[Dict[str, str]]) -> str:
        """Get response from Anthropic Claude API."""
        client = cast(Anthropic, self.client)
        system_message = ""
        formatted_messages = []
        
        for msg in messages:
            if msg["role"] == "system":
                system_message = msg["content"]
            else:
                formatted_messages.append({
                    "role": msg["role"],
                    "content": msg["content"]
                })
        
        kwargs: Dict[str, Any] = {
            "model": self.model,
            "messages": formatted_messages,
            "max_tokens": 1000,
            "temperature": 0.7
        }
        
        if system_message:
            kwargs["system"] = system_message
        
        response = client.messages.create(**kwargs)  # type: ignore
        return response.content[0].text
    
    async def _get_gemini_response(self, messages: List[Dict[str, str]]) -> str:
        """Get response from Google Gemini API."""
        chat_history = []
        latest_message = ""
        
        for msg in messages:
            if msg["role"] == "system":
                continue
            
            role = "user" if msg["role"] == "user" else "model"
            
            if msg == messages[-1]:
                latest_message = msg["content"]
            else:
                chat_history.append({
                    "role": role,
                    "parts": [msg["content"]]
                })
        
        chat = self.client.start_chat(history=chat_history)  # type: ignore
        response = chat.send_message(latest_message)  # type: ignore
        
        return response.text  # type: ignore
