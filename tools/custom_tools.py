"""
Custom tools for the Digital Twin CrewAI system
"""

import json
import os
from typing import Dict, List, Any
from crewai_tools import BaseTool
from pydantic import BaseModel, Field


class InstagramDataTool(BaseTool):
    name: str = "Instagram Data Tool"
    description: str = "Retrieves Instagram posts and stories data based on search criteria"
    
    def _run(self, search_query: str = "", post_type: str = "all") -> str:
        """Search Instagram data based on query and type"""
        try:
            # Limit search query length to prevent issues
            if len(search_query) > 200:
                search_query = search_query[:200]
            
            data_dir = "data/instagram"
            results = []
            
            if post_type in ["all", "posts"]:
                posts_file = os.path.join(data_dir, "posts_metadata.json")
                if os.path.exists(posts_file):
                    with open(posts_file, 'r') as f:
                        posts_data = json.load(f)
                        results.extend(posts_data)
            
            if post_type in ["all", "stories"]:
                stories_file = os.path.join(data_dir, "stories_metadata.json")
                if os.path.exists(stories_file):
                    with open(stories_file, 'r') as f:
                        stories_data = json.load(f)
                        results.extend(stories_data)
            
            # Simple keyword matching for search with limits
            if search_query:
                filtered_results = []
                query_lower = search_query.lower()
                for item in results[:50]:  # Limit to first 50 items to prevent long processing
                    if (query_lower in item.get('caption', '').lower() or 
                        query_lower in item.get('content', '').lower() or
                        any(query_lower in tag.lower() for tag in item.get('hashtags', []))):
                        filtered_results.append(item)
                results = filtered_results
            
            # Limit results to prevent overwhelming output
            if len(results) > 10:
                results = results[:10]
            
            return json.dumps(results, indent=2)
            
        except Exception as e:
            return f"Error retrieving Instagram data: {str(e)}"


class LinkedInDataTool(BaseTool):
    name: str = "LinkedIn Data Tool"
    description: str = "Retrieves LinkedIn posts and profile data based on search criteria"
    
    def _run(self, search_query: str = "", data_type: str = "posts") -> str:
        """Search LinkedIn data based on query and type"""
        try:
            # Limit search query length to prevent issues
            if len(search_query) > 200:
                search_query = search_query[:200]
            
            data_dir = "data/linkedin"
            results = []
            
            if data_type == "posts":
                posts_file = os.path.join(data_dir, "posts_metadata.json")
                if os.path.exists(posts_file):
                    with open(posts_file, 'r') as f:
                        posts_data = json.load(f)
                        results.extend(posts_data)
            
            elif data_type == "profile":
                profile_file = os.path.join(data_dir, "profile_metadata.json")
                if os.path.exists(profile_file):
                    with open(profile_file, 'r') as f:
                        profile_data = json.load(f)
                        results.append(profile_data)
            
            # Simple keyword matching for search with limits
            if search_query:
                filtered_results = []
                query_lower = search_query.lower()
                for item in results[:50]:  # Limit to first 50 items to prevent long processing
                    if (query_lower in item.get('content', '').lower() or 
                        query_lower in item.get('headline', '').lower() or
                        any(query_lower in tag.lower() for tag in item.get('hashtags', []))):
                        filtered_results.append(item)
                results = filtered_results
            
            # Limit results to prevent overwhelming output
            if len(results) > 10:
                results = results[:10]
            
            return json.dumps(results, indent=2)
            
        except Exception as e:
            return f"Error retrieving LinkedIn data: {str(e)}"


class ToneAnalysisTool(BaseTool):
    name: str = "Tone Analysis Tool"
    description: str = "Analyzes the tone and intent of user questions to determine routing"
    
    def _run(self, question: str) -> str:
        """Analyze question tone and determine routing"""
        question_lower = question.lower()
        
        # Instagram-related keywords
        instagram_keywords = [
            'instagram', 'photo', 'picture', 'story', 'post', 'beach', 'vacation',
            'workout', 'fitness', 'coffee', 'food', 'travel', 'fun', 'personal'
        ]
        
        # LinkedIn-related keywords
        linkedin_keywords = [
            'linkedin', 'work', 'career', 'job', 'professional', 'business',
            'project', 'team', 'achievement', 'certification', 'skill', 'industry'
        ]
        
        instagram_score = sum(1 for keyword in instagram_keywords if keyword in question_lower)
        linkedin_score = sum(1 for keyword in linkedin_keywords if keyword in question_lower)
        
        # Determine routing
        if instagram_score > linkedin_score:
            routing = "instagram"
        elif linkedin_score > instagram_score:
            routing = "linkedin"
        else:
            routing = "both"
        
        return json.dumps({
            "question": question,
            "instagram_score": instagram_score,
            "linkedin_score": linkedin_score,
            "routing": routing,
            "reasoning": f"Instagram score: {instagram_score}, LinkedIn score: {linkedin_score}"
        })


class ResponseSynthesisTool(BaseTool):
    name: str = "Response Synthesis Tool"
    description: str = "Synthesizes responses from multiple data sources into a coherent answer"
    
    def _run(self, instagram_context: str = "", linkedin_context: str = "", question: str = "") -> str:
        """Synthesize context from multiple sources"""
        try:
            # Parse the contexts
            instagram_data = json.loads(instagram_context) if instagram_context else []
            linkedin_data = json.loads(linkedin_context) if linkedin_context else []
            
            synthesis = {
                "question": question,
                "sources_used": [],
                "key_insights": [],
                "recommended_response": ""
            }
            
            if instagram_data:
                synthesis["sources_used"].append("Instagram")
                # Extract key insights from Instagram data
                for item in instagram_data:
                    if 'caption' in item:
                        synthesis["key_insights"].append(f"Instagram: {item['caption']}")
                    elif 'content' in item:
                        synthesis["key_insights"].append(f"Instagram Story: {item['content']}")
            
            if linkedin_data:
                synthesis["sources_used"].append("LinkedIn")
                # Extract key insights from LinkedIn data
                for item in linkedin_data:
                    if 'content' in item:
                        synthesis["key_insights"].append(f"LinkedIn: {item['content']}")
                    elif 'headline' in item:
                        synthesis["key_insights"].append(f"Profile: {item['headline']}")
            
            return json.dumps(synthesis, indent=2)
            
        except Exception as e:
            return f"Error synthesizing response: {str(e)}"
