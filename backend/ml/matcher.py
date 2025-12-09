import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
from typing import Dict, List, Any

class PartnerMatcher:
    """
    CMI-lite (Capability Match Index) Engine.
    Matches project requirements (Scope) with partner mandates/budgets (Capacity).
    """

    def __init__(self):
        self.model = RandomForestRegressor(n_estimators=100, random_state=42)
        self.scaler = StandardScaler()
        self.is_trained = False
        
        # Mock training data for demonstration
        self._feature_columns = ['budget', 'staff_count', 'scope_alignment_score']

    def preprocess(self, data: List[Dict[str, Any]]) -> pd.DataFrame:
        """
        Convert list of partner dictionaries to DataFrame and scale features.
        """
        df = pd.DataFrame(data)
        # Ensure correct columns exist, fill missing with 0
        for col in self._feature_columns:
            if col not in df.columns:
                df[col] = 0.0
                
        return df[self._feature_columns]

    def train(self, training_data: List[Dict[str, Any]], labels: List[float]):
        """
        Train the simplified CMI-lite model.
        
        Args:
            training_data: List of dicts with keys 'budget', 'staff_count', 'scope_alignment_score'
            labels: List of float scores (0-100) representing 'Match Score'
        """
        X = self.preprocess(training_data)
        X_scaled = self.scaler.fit_transform(X)
        self.model.fit(X_scaled, labels)
        self.is_trained = True
        print("PartnerMatcher model trained successfully.")

    def predict(self, candidate_data: Dict[str, Any]) -> float:
        """
        Predict the Match Score (0-100) for a single candidate.
        """
        if not self.is_trained:
            raise RuntimeError("Model is not trained. Call train() first.")
            
        X = self.preprocess([candidate_data])
        X_scaled = self.scaler.transform(X)
        prediction = self.model.predict(X_scaled)
        return float(prediction[0])
