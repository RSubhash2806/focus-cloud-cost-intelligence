"""Build prompts for LLM generation."""

from typing import List, Dict

class PromptBuilder:
    """Build context-aware prompts for cost analysis."""
    
    def __init__(self):
        """Initialize prompt builder."""
        self.system_prompt = """You are an expert cloud cost analyst. 
        Analyze the provided cloud cost data and answer questions about cost optimization, 
        trends, and recommendations."""
    
    def build_prompt(self, query: str, context: str, entity_data: Dict) -> str:
        """Build a complete prompt with context and query."""
        prompt = f"""System: {self.system_prompt}

Context:
{context}

Query: {query}

Please provide a detailed analysis."""
        return prompt
    
    def build_summary_prompt(self, entities: List[Dict]) -> str:
        """Build prompt for summarizing cost data."""
        pass
    
    def build_recommendation_prompt(self, cost_data: Dict, trends: List[Dict]) -> str:
        """Build prompt for cost optimization recommendations."""
        pass
