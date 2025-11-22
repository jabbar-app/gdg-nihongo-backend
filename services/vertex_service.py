import os
from pathlib import Path
from vertexai.generative_models import GenerativeModel
import vertexai


def load_prompt_template(sentence: str) -> str:
    """Load prompt template and replace sentence placeholder."""
    prompt_path = Path(__file__).parent.parent / "prompts" / "analyze_prompt.txt"
    with open(prompt_path, "r", encoding="utf-8") as f:
        template = f.read()
    return template.replace("{{sentence}}", sentence)


def initialize_vertex_ai():
    """Initialize Vertex AI client with environment variables."""
    project_id = os.getenv("VERTEX_PROJECT_ID")
    location = os.getenv("VERTEX_LOCATION", "asia-northeast1")
    
    if not project_id:
        raise ValueError("VERTEX_PROJECT_ID environment variable is required")
    
    vertexai.init(project=project_id, location=location)


def analyze(sentence: str) -> str:
    """
    Analyze Japanese sentence using Vertex AI.
    
    Args:
        sentence: Japanese sentence to analyze
        
    Returns:
        Raw response text from Vertex AI
    """
    # Initialize Vertex AI (safe to call multiple times)
    # In Cloud Run, this may already be initialized, but calling again is safe
    initialize_vertex_ai()
    
    # Get model name from environment
    model_name = os.getenv("VERTEX_MODEL", "gemini-1.5-flash")
    
    # Load and format prompt
    prompt = load_prompt_template(sentence)
    
    # Initialize model
    model = GenerativeModel(model_name)
    
    # Generate content with deterministic settings
    response = model.generate_content(
        prompt,
        generation_config={
            "temperature": 0.3,  # Low temperature for consistency
            "max_output_tokens": 2048,
        }
    )
    
    return response.text

