# Digital Twin CrewAI System

A multi-agent AI system that creates a digital twin of yourself using CrewAI, combining data from Instagram and LinkedIn to provide personalized responses.

## 🤖 System Overview

This system uses 4 specialized AI agents working together:

1. **Router Agent** - Analyzes questions and routes them to appropriate data sources
2. **Instagram Agent** - Handles personal life data (posts, stories, visual content)
3. **LinkedIn Agent** - Handles professional data (posts, profile, career info)
4. **Response Agent** - Synthesizes all information into authentic responses

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Set up Environment
```bash
# Copy the example environment file
cp env_example.txt .env

# Edit .env and add your OpenAI API key
OPENAI_API_KEY=your_openai_api_key_here
```

### 3. Run the System
```bash
python digital_twin_crew.py
```

## 📁 Project Structure

```
digital_twin/
├── data/
│   ├── instagram/
│   │   ├── posts_metadata.json      # Instagram posts data
│   │   └── stories_metadata.json    # Instagram stories data
│   └── linkedin/
│       ├── posts_metadata.json      # LinkedIn posts data
│       └── profile_metadata.json    # LinkedIn profile data
├── tools/
│   └── custom_tools.py              # Custom CrewAI tools
├── digital_twin_crew.py             # Main system file
├── requirements.txt                 # Python dependencies
└── README.md                       # This file
```

## 🛠️ Features

### Multi-Agent Architecture
- **Intelligent Routing**: Automatically determines which data sources to use
- **Visual Analysis**: Processes Instagram images using CrewAI's VisionTool
- **Professional Insights**: Analyzes LinkedIn content for career context
- **Authentic Responses**: Maintains your personal voice and style

### Data Sources
- **Instagram**: Posts, stories, captions, hashtags, visual content
- **LinkedIn**: Professional posts, profile information, career achievements
- **Mock Data**: Pre-populated with sample data for testing

### CrewAI Tools Used
- `FileReadTool` - Read data files
- `DirectoryReadTool` - Batch file processing
- `VisionTool` - Image analysis
- Custom tools for data retrieval and synthesis

## 💬 Example Questions

Try asking questions like:

**Personal Life (Instagram)**
- "What was I doing at the beach?"
- "Tell me about my workout routine"
- "What's my coffee preference?"

**Professional Life (LinkedIn)**
- "What are my recent work achievements?"
- "Tell me about my career progression"
- "What skills do I have?"

**Mixed Questions**
- "How do I balance work and personal life?"
- "What are my interests outside of work?"

## 🔧 Customization

### Adding Your Own Data
1. Replace the mock data in `data/` folders with your actual social media data
2. Update the metadata schemas to match your data structure
3. Modify the custom tools in `tools/custom_tools.py` if needed

### Extending the System
- Add more social media platforms by creating new agents
- Implement real-time data fetching from APIs
- Add more sophisticated analysis tools
- Integrate with databases for persistent storage

## 🎯 How It Works

1. **Question Analysis**: Router agent analyzes your question's tone and intent
2. **Data Retrieval**: Relevant agents fetch data from Instagram/LinkedIn
3. **Context Processing**: Visual and text content is analyzed
4. **Response Synthesis**: All insights are combined into an authentic response
5. **Quality Assurance**: Response is validated for authenticity and relevance

## 📊 Mock Data Included

The system comes with sample data including:
- 3 Instagram posts (beach vacation, workout, coffee coding)
- 2 Instagram stories (meditation, lunch)
- 3 LinkedIn posts (ML certification, book review, innovation award)
- Complete LinkedIn profile with experience and skills

## 🔮 Future Enhancements

- Real-time social media API integration
- Advanced personality modeling
- Multi-language support
- Voice interaction capabilities
- Mobile app interface
- Advanced analytics and insights

## 🤝 Contributing

Feel free to extend this system with:
- New data sources
- Advanced analysis tools
- Better response generation
- UI/UX improvements

## 📝 License

This project is open source and available under the MIT License.
