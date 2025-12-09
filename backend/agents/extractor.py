from typing import Dict, Any, Optional
import re

class FeatureAgent:
    """
    FeatureAgent: Extracts structured data (Budget, Staff Count, Scope) for the ML model.
    """
    def __init__(self):
        # In a real scenario, this might use an LLM or specific NER model
        pass

    def extract_features(self, text: str) -> Dict[str, Any]:
        """
        Extract budget, staff_count, and scope_alignment keys from text.
        """
        features = {
            "budget": 0.0,
            "staff_count": 0,
            "scope_alignment_score": 0.0 # Placeholder for calculated score
        }
        
        # Simple heuristic/Regex extraction for demo purposes
        # Looking for patterns like "$50,000" or "Budget: 50000"
        budget_match = re.search(r'budget[:\s\$]+([\d,]+)', text, re.IGNORECASE)
        if budget_match:
            try:
                features["budget"] = float(budget_match.group(1).replace(',', ''))
            except:
                pass

        staff_match = re.search(r'staff[:\s]+(\d+)', text, re.IGNORECASE)
        if staff_match:
            try:
                features["staff_count"] = int(staff_match.group(1))
            except:
                pass
                
        # Mock scope alignment based on keywords
        keywords = ["sustainability", "governance", "ai", "policy"]
        match_count = sum(1 for k in keywords if k in text.lower())
        features["scope_alignment_score"] = min(match_count * 25.0, 100.0)
        
        return features
