"""
AI Chatbot API Connection Test Script
Tests all endpoints and verifies API connectivity
"""

import requests
import json
from datetime import datetime

# Configuration
BASE_URL = "http://localhost:5000"
SESSION_ID = f"test_session_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

# Colors for terminal output
class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    END = '\033[0m'

def print_success(message):
    print(f"{Colors.GREEN}✓ {message}{Colors.END}")

def print_error(message):
    print(f"{Colors.RED}✗ {message}{Colors.END}")

def print_info(message):
    print(f"{Colors.BLUE}ℹ {message}{Colors.END}")

def print_warning(message):
    print(f"{Colors.YELLOW}⚠ {message}{Colors.END}")

def print_section(title):
    print(f"\n{Colors.BLUE}{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}{Colors.END}\n")

# Test 1: Health Check
def test_health_check():
    print_section("TEST 1: Health Check")
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=5)
        
        if response.status_code == 200:
            print_success(f"Health check passed: {response.json()}")
            return True
        else:
            print_error(f"Health check failed with status: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print_error("Connection failed! Is the server running?")
        print_warning(f"Make sure to run: uvicorn app.main:app --reload --host 0.0.0.0 --port 5000")
        return False
    except Exception as e:
        print_error(f"Health check error: {str(e)}")
        return False

# Test 2: Send Chat Message
def test_chat_message():
    print_section("TEST 2: Send Chat Message")
    try:
        payload = {
            "message": "Hello! This is a test message. Please respond with 'Test successful'.",
            "session_id": SESSION_ID
        }
        
        print_info(f"Sending message: {payload['message']}")
        print_info(f"Session ID: {SESSION_ID}")
        
        response = requests.post(
            f"{BASE_URL}/api/chat",
            json=payload,
            headers={"Content-Type": "application/json"},
            timeout=30
        )
        
        if response.status_code == 200:
            data = response.json()
            print_success("Chat message sent successfully!")
            print_info(f"AI Response: {data.get('response', 'No response')[:100]}...")
            print_info(f"Session ID: {data.get('session_id', 'N/A')}")
            print_info(f"Message Count: {data.get('message_count', 'N/A')}")
            return True
        else:
            print_error(f"Chat failed with status: {response.status_code}")
            print_error(f"Response: {response.text}")
            return False
            
    except requests.exceptions.Timeout:
        print_error("Request timed out! AI provider might be slow or unavailable.")
        return False
    except Exception as e:
        print_error(f"Chat error: {str(e)}")
        return False

# Test 3: Send Follow-up Message
def test_follow_up_message():
    print_section("TEST 3: Send Follow-up Message (Same Session)")
    try:
        payload = {
            "message": "What was my previous message?",
            "session_id": SESSION_ID
        }
        
        print_info("Testing conversation context...")
        
        response = requests.post(
            f"{BASE_URL}/api/chat",
            json=payload,
            headers={"Content-Type": "application/json"},
            timeout=30
        )
        
        if response.status_code == 200:
            data = response.json()
            print_success("Follow-up message sent successfully!")
            print_info(f"AI Response: {data.get('response', 'No response')[:100]}...")
            print_info(f"Message Count: {data.get('message_count', 'N/A')}")
            return True
        else:
            print_error(f"Follow-up failed with status: {response.status_code}")
            return False
            
    except Exception as e:
        print_error(f"Follow-up error: {str(e)}")
        return False

# Test 4: Get Chat History
def test_get_history():
    print_section("TEST 4: Get Chat History")
    try:
        response = requests.get(
            f"{BASE_URL}/api/history/{SESSION_ID}",
            timeout=5
        )
        
        if response.status_code == 200:
            data = response.json()
            messages = data.get('messages', [])
            print_success(f"Retrieved chat history: {len(messages)} messages")
            
            for i, msg in enumerate(messages, 1):
                role = msg.get('role', 'unknown')
                content = msg.get('content', '')[:50]
                print_info(f"  Message {i} ({role}): {content}...")
            
            return True
        else:
            print_error(f"Get history failed with status: {response.status_code}")
            return False
            
    except Exception as e:
        print_error(f"Get history error: {str(e)}")
        return False

# Test 5: Clear Chat History
def test_clear_history():
    print_section("TEST 5: Clear Chat History")
    try:
        response = requests.delete(
            f"{BASE_URL}/api/history/{SESSION_ID}",
            timeout=5
        )
        
        if response.status_code == 200:
            data = response.json()
            print_success(f"History cleared: {data.get('message', 'Success')}")
            return True
        else:
            print_error(f"Clear history failed with status: {response.status_code}")
            return False
            
    except Exception as e:
        print_error(f"Clear history error: {str(e)}")
        return False

# Test 6: Verify History is Empty
def test_verify_empty_history():
    print_section("TEST 6: Verify History is Empty")
    try:
        response = requests.get(
            f"{BASE_URL}/api/history/{SESSION_ID}",
            timeout=5
        )
        
        if response.status_code == 200:
            data = response.json()
            messages = data.get('messages', [])
            
            if len(messages) == 0:
                print_success("History is empty (as expected)")
                return True
            else:
                print_warning(f"History still contains {len(messages)} messages")
                return False
        else:
            print_error(f"Verify empty failed with status: {response.status_code}")
            return False
            
    except Exception as e:
        print_error(f"Verify empty error: {str(e)}")
        return False

# Test 7: Test Error Handling (Empty Message)
def test_error_handling():
    print_section("TEST 7: Error Handling (Empty Message)")
    try:
        payload = {
            "message": "",
            "session_id": SESSION_ID
        }
        
        response = requests.post(
            f"{BASE_URL}/api/chat",
            json=payload,
            headers={"Content-Type": "application/json"},
            timeout=5
        )
        
        if response.status_code == 422:
            print_success("Validation error caught correctly (422)")
            return True
        elif response.status_code == 400:
            print_success("Bad request error caught correctly (400)")
            return True
        else:
            print_warning(f"Expected error status, got: {response.status_code}")
            return False
            
    except Exception as e:
        print_error(f"Error handling test failed: {str(e)}")
        return False

# Main test runner
def run_all_tests():
    print_section("AI CHATBOT API CONNECTION TEST")
    print_info(f"Base URL: {BASE_URL}")
    print_info(f"Test Session ID: {SESSION_ID}")
    print_info(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    tests = [
        ("Health Check", test_health_check),
        ("Send Chat Message", test_chat_message),
        ("Send Follow-up Message", test_follow_up_message),
        ("Get Chat History", test_get_history),
        ("Clear Chat History", test_clear_history),
        ("Verify Empty History", test_verify_empty_history),
        ("Error Handling", test_error_handling),
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except KeyboardInterrupt:
            print_warning("\n\nTests interrupted by user")
            break
        except Exception as e:
            print_error(f"Unexpected error in {test_name}: {str(e)}")
            results.append((test_name, False))
    
    # Summary
    print_section("TEST SUMMARY")
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "PASSED" if result else "FAILED"
        color = Colors.GREEN if result else Colors.RED
        print(f"{color}{status:8}{Colors.END} - {test_name}")
    
    print(f"\n{Colors.BLUE}{'='*60}{Colors.END}")
    
    if passed == total:
        print_success(f"All tests passed! ({passed}/{total})")
        print_info("Your API is working correctly! ✨")
    else:
        print_warning(f"Some tests failed: {passed}/{total} passed")
        print_info("Check the errors above for details")
    
    print(f"{Colors.BLUE}{'='*60}{Colors.END}\n")

if __name__ == "__main__":
    try:
        run_all_tests()
    except KeyboardInterrupt:
        print_warning("\n\nTest script terminated by user")
    except Exception as e:
        print_error(f"Fatal error: {str(e)}")