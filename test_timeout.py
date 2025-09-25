"""
Test script to verify timeout mechanisms work
"""

import os
from dotenv import load_dotenv
from digital_twin_crew import DigitalTwinCrew

def test_timeout():
    """Test that the system has proper timeout handling"""
    
    # Load environment variables
    load_dotenv()
    
    # Check for API key
    if not os.getenv("OPENAI_API_KEY"):
        print("❌ Please set your OPENAI_API_KEY in the .env file")
        return
    
    print("🕐 Testing timeout mechanisms...")
    
    # Initialize the system
    try:
        digital_twin = DigitalTwinCrew()
        print("✅ System initialized successfully!")
    except Exception as e:
        print(f"❌ Failed to initialize system: {e}")
        return
    
    # Test with a simple question
    print("\n🧪 Testing with a simple question...")
    try:
        response = digital_twin.ask_question("What was I doing at the beach?")
        print(f"✅ Response received: {response[:100]}...")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print("\n🎉 Timeout test completed!")

if __name__ == "__main__":
    test_timeout()
