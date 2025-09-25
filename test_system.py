"""
Test script for the Digital Twin CrewAI System
"""

import os
from dotenv import load_dotenv
from digital_twin_crew import DigitalTwinCrew

def test_digital_twin():
    """Test the digital twin system with sample questions"""
    
    # Load environment variables
    load_dotenv()
    
    # Check for API key
    if not os.getenv("OPENAI_API_KEY"):
        print("❌ Please set your OPENAI_API_KEY in the .env file")
        return
    
    print("🤖 Testing Digital Twin System...")
    print("=" * 50)
    
    # Initialize the system
    try:
        digital_twin = DigitalTwinCrew()
        print("✅ System initialized successfully!")
    except Exception as e:
        print(f"❌ Failed to initialize system: {e}")
        return
    
    # Test questions
    test_questions = [
        "What was I doing at the beach?",
        "Tell me about my recent work achievements",
        "What's my fitness routine like?",
        "What books have I been reading?",
        "How do I balance work and personal life?"
    ]
    
    print(f"\n🧪 Running {len(test_questions)} test questions...")
    print("=" * 50)
    
    for i, question in enumerate(test_questions, 1):
        print(f"\n📝 Test {i}: {question}")
        print("-" * 40)
        
        try:
            response = digital_twin.ask_question(question)
            print(f"✅ Response: {response}")
        except Exception as e:
            print(f"❌ Error: {e}")
        
        print("-" * 40)
    
    print("\n🎉 Testing completed!")

if __name__ == "__main__":
    test_digital_twin()
