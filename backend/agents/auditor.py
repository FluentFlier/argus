import json
from typing import List, Dict, Any
from langchain_community.chat_models import ChatOpenAI
from langchain.schema import HumanMessage, SystemMessage
from gov_graph_system.config import AD8_CATEGORIES, AUDITOR_PROMPT

class AuditorAgent:
    """
    AuditorAgent: Analyzes policy documents for AD-8 compliance/evidence.
    """
    def __init__(self, model_name: str = "gpt-4-turbo"):
        self.llm = ChatOpenAI(temperature=0, model_name=model_name)

    def analyze_text(self, text: str) -> List[Dict[str, str]]:
        """
        Extract AD-8 evidence from text.
        Returns a list of dicts with keys: Hook, Quote, Citation.
        """
        categories_str = ", ".join(AD8_CATEGORIES.keys())
        formatted_prompt = AUDITOR_PROMPT.format(categories=categories_str)
        
        # In a real system, you might chunk the text if it's too long
        response = self.llm.invoke([
            SystemMessage(content=formatted_prompt),
            HumanMessage(content=f"Document Text:\n{text[:10000]}...") # Truncate for safety in scaffold
        ])
        
        try:
            # Expecting JSON output from the LLM
            content = response.content.strip()
            # Handle potential markdown code blocks
            if content.startswith("```json"):
                content = content[7:-3]
            
            evidence = json.loads(content)
            return evidence
        except json.JSONDecodeError:
            print("Error decoding LLM response.")
            return []
