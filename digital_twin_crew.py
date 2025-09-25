"""
Digital Twin CrewAI System
A multi-agent system that creates a digital twin using Instagram and LinkedIn data
"""

import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process
from crewai_tools import FileReadTool, DirectoryReadTool
from tools.custom_tools import InstagramDataTool, LinkedInDataTool, ToneAnalysisTool, ResponseSynthesisTool

# Load environment variables
load_dotenv()

class DigitalTwinCrew:
    def __init__(self):
        self.setup_agents()
        self.setup_tasks()
        self.setup_crew()
    
    def setup_agents(self):
        """Initialize all agents with their roles and tools"""
        
        # Router Agent - Analyzes questions and routes to appropriate agents
        self.router_agent = Agent(
            role="Question Router and Analyzer",
            goal="Analyze user questions and route them to the most appropriate data sources (Instagram, LinkedIn, or both)",
            backstory="""You are an expert at understanding user intent and question analysis. 
            You excel at determining whether questions are about personal life (Instagram), 
            professional life (LinkedIn), or require both perspectives. You're skilled at 
            tone analysis and context understanding.
            
            IMPORTANT: Provide your analysis and STOP. Do not ask other agents questions.
            Just analyze and provide routing recommendations.""",
            tools=[ToneAnalysisTool()],
            verbose=True,
            allow_delegation=False
        )
        
        # Instagram Agent - Handles Instagram data and visual content
        self.instagram_agent = Agent(
            role="Instagram Data Specialist",
            goal="Retrieve and analyze Instagram posts, stories, and visual content to provide personal life context",
            backstory="""You are an expert in social media analysis, particularly Instagram content. 
            You understand visual storytelling, personal moments, and lifestyle content. 
            You can analyze both text and visual elements to provide comprehensive insights 
            about personal experiences, hobbies, and life events.
            
            IMPORTANT: Use the InstagramDataTool to retrieve data from the data/instagram/ folder.
            Do NOT try to read files that don't exist. The InstagramDataTool will handle all data retrieval.
            Do NOT ask other agents questions. Just retrieve data and provide your analysis.""",
            tools=[
                InstagramDataTool()
            ],
            verbose=True,
            multimodal=True,  # Enable image processing
            allow_delegation=False
        )
        
        # LinkedIn Agent - Handles professional data
        self.linkedin_agent = Agent(
            role="LinkedIn Professional Data Specialist", 
            goal="Retrieve and analyze LinkedIn posts, profile data, and professional content to provide career and business context",
            backstory="""You are an expert in professional networking and career analysis. 
            You understand business communications, professional achievements, industry trends, 
            and career development. You excel at interpreting professional posts, skills, 
            and career progression to provide business-focused insights.
            
            IMPORTANT: Use the LinkedInDataTool to retrieve data from the data/linkedin/ folder.
            Do NOT try to read files that don't exist. The LinkedInDataTool will handle all data retrieval.
            Do NOT ask other agents questions. Just retrieve data and provide your analysis.""",
            tools=[
                LinkedInDataTool()
            ],
            verbose=True,
            allow_delegation=False
        )
        
        # Response Agent - Synthesizes all information into final response
        self.response_agent = Agent(
            role="Personal Voice Synthesizer",
            goal="Synthesize information from multiple sources and generate authentic, personalized responses that match the user's voice and style",
            backstory="""You are the master synthesizer who understands the user's personality, 
            communication style, and voice. You excel at combining insights from different 
            sources (personal and professional) into coherent, authentic responses that 
            sound like the user themselves. You maintain consistency in tone and personality 
            across all responses.""",
            tools=[ResponseSynthesisTool()],
            verbose=True
        )
    
    def setup_tasks(self):
        """Define tasks for each agent"""
        
        # Router Task
        self.router_task = Task(
            description="""Analyze the user's question: '{question}'
            
            Your job is to:
            1. Analyze the tone, intent, and context of the question
            2. Determine which data sources are most relevant (Instagram, LinkedIn, or both)
            3. Provide routing recommendations with reasoning
            
            Use the ToneAnalysisTool to analyze the question and determine the best routing strategy.""",
            expected_output="A JSON object with routing analysis including: question analysis, recommended agents, and reasoning",
            agent=self.router_agent
        )
        
        # Instagram Task
        self.instagram_task = Task(
            description="""Based on the routing analysis, retrieve relevant Instagram data for the question: '{question}'
            
            Your job is to:
            1. Use the InstagramDataTool to search Instagram posts and stories for relevant content
            2. Analyze the retrieved data for personal experiences, lifestyle, and activities
            3. Extract key insights that help answer the user's question
            4. Provide context from the Instagram data
            
            CRITICAL: 
            - Use ONLY the InstagramDataTool. Do not try to read files directly.
            - Do NOT ask other agents questions or delegate tasks.
            - Provide your analysis and STOP. Do not continue the conversation.
            - Focus on personal life aspects, hobbies, travel, food, fitness, and lifestyle content.""",
            expected_output="Relevant Instagram data and insights formatted as JSON, including posts, stories, and visual analysis",
            agent=self.instagram_agent,
            context=[self.router_task]
        )
        
        # LinkedIn Task  
        self.linkedin_task = Task(
            description="""Based on the routing analysis, retrieve relevant LinkedIn data for the question: '{question}'
            
            Your job is to:
            1. Use the LinkedInDataTool to search LinkedIn posts and profile data for relevant content
            2. Extract professional insights, achievements, and career information
            3. Analyze business communications and industry-related content
            4. Provide context that helps answer the user's question
            
            CRITICAL: 
            - Use ONLY the LinkedInDataTool. Do not try to read files directly.
            - Do NOT ask other agents questions or delegate tasks.
            - Provide your analysis and STOP. Do not continue the conversation.
            - Focus on professional achievements, career development, industry insights, and business communications.""",
            expected_output="Relevant LinkedIn data and insights formatted as JSON, including posts, profile information, and professional context",
            agent=self.linkedin_agent,
            context=[self.router_task]
        )
        
        # Response Synthesis Task
        self.response_task = Task(
            description="""Synthesize all the gathered information to create a comprehensive, authentic response to: '{question}'
            
            Your job is to:
            1. Combine insights from Instagram and LinkedIn data
            2. Generate a response that matches the user's personal voice and style
            3. Ensure the response is authentic, helpful, and comprehensive
            4. Maintain consistency with the user's personality and communication patterns
            
            CRITICAL: 
            - Do NOT ask other agents questions or delegate tasks.
            - Provide your final response and STOP. This is the end of the conversation.
            - The response should sound like the user themselves answering the question, 
            incorporating relevant personal and professional context naturally.""",
            expected_output="A natural, authentic response that answers the user's question using insights from both personal and professional data",
            agent=self.response_agent,
            context=[self.router_task, self.instagram_task, self.linkedin_task]
        )
    
    def setup_crew(self):
        """Initialize the crew with all agents and tasks"""
        self.crew = Crew(
            agents=[
                self.router_agent,
                self.instagram_agent, 
                self.linkedin_agent,
                self.response_agent
            ],
            tasks=[
                self.router_task,
                self.instagram_task,
                self.linkedin_task,
                self.response_task
            ],
            process=Process.sequential,
            verbose=True,
            max_iter=3,  # Limit iterations to prevent infinite loops
            max_execution_time=60  # 60 second timeout
        )
    
    def ask_question(self, question: str) -> str:
        """Process a user question through the digital twin system"""
        try:
            # Update task descriptions with the actual question
            self.router_task.description = self.router_task.description.format(question=question)
            self.instagram_task.description = self.instagram_task.description.format(question=question)
            self.linkedin_task.description = self.linkedin_task.description.format(question=question)
            self.response_task.description = self.response_task.description.format(question=question)
            
            # Execute the crew with timeout and error handling
            import signal
            
            def timeout_handler(signum, frame):
                raise TimeoutError("Digital twin processing timed out after 60 seconds")
            
            # Set timeout for 60 seconds
            signal.signal(signal.SIGALRM, timeout_handler)
            signal.alarm(60)
            
            try:
                result = self.crew.kickoff()
                signal.alarm(0)  # Cancel the alarm
                return result
            except TimeoutError:
                signal.alarm(0)  # Cancel the alarm
                return "Sorry, the digital twin processing timed out. Please try a simpler question."
            
        except Exception as e:
            return f"Error processing question: {str(e)}"


def main():
    """Main function to run the digital twin system"""
    print("🤖 Initializing Digital Twin CrewAI System...")
    
    # Check for OpenAI API key
    if not os.getenv("OPENAI_API_KEY"):
        print("❌ Please set your OPENAI_API_KEY in the .env file")
        print("📝 Copy env_example.txt to .env and add your API key")
        return
    
    # Initialize the digital twin crew
    digital_twin = DigitalTwinCrew()
    
    print("✅ Digital Twin System Ready!")
    print("\n" + "="*50)
    print("Ask me anything about yourself!")
    print("Examples:")
    print("- 'What was I doing at the beach?'")
    print("- 'Tell me about my recent work achievements'")
    print("- 'What's my fitness routine like?'")
    print("- 'Show me my recent professional posts'")
    print("="*50 + "\n")
    
    while True:
        try:
            question = input("\n💭 Your question: ").strip()
            
            if question.lower() in ['quit', 'exit', 'bye']:
                print("👋 Goodbye!")
                break
            
            if not question:
                continue
                
            print(f"\n🔄 Processing: {question}")
            print("-" * 50)
            
            response = digital_twin.ask_question(question)
            print(f"\n🤖 Digital Twin Response:\n{response}")
            print("-" * 50)
            
        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"❌ Error: {str(e)}")


if __name__ == "__main__":
    main()
