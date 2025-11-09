import torch
from app.model_loader import ModelLoader
from app.explainer import ExplanationEngine
from fastapi.responses import JSONResponse
class DetectorPipeline:
    def __init__(self):
        # Initialize components
        self.loader = ModelLoader()
        self.explainer = ExplanationEngine()
        self.initialized = True  # Flag to track initialization

    def analyze(self, title, content):
        """
        Analyze an article for clickbait detection.
        
        Args:
            title: Article title (str)
            content: Article content (str)
            
        Returns:
            tuple: (score, label, explanation)
                - score: float between 0 and 1
                - label: "clickbait" or "clean"
                - explanation: str explaining the prediction
        """
        # Validate inputs
        if not title or not isinstance(title, str):
            raise ValueError("Title must be a non-empty string")
        if not content or not isinstance(content, str):
            raise ValueError("Content must be a non-empty string")
        
        # Encode inputs
        inputs = self.loader.encode(title, content)

        # Get model prediction
        with torch.no_grad():
            outputs = self.loader.model(**inputs)
            # Handle both single output and multi-output logits
            logits = outputs.logits
            if logits.dim() > 1:
                logits = logits.squeeze()
            score = torch.sigmoid(logits).item()
            # Ensure score is in [0, 1] range
            score = max(0.0, min(1.0, score))

        # Determine label
        label = "clickbait" if score > 0.7 else "clean"

        # Generate explanation: prefer an LLM-produced explanation that takes
        # both title and content into account (via ModelLoader). Fall back to
        # the heuristic explainer if the model cannot produce one.
        explanation = self.explainer.generate(title, score, content=content, loader=self.loader)

        # Return raw values for the caller (API layer will build the JSON response)
        return score, label, explanation
