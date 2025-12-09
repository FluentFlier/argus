
# AD-8 Framework Definitions
AD8_CATEGORIES = {
    "Build": "Constructing, creating, or developing new systems, infrastructure, or capabilities.",
    "Complain": "Expressing dissatisfaction, grievance, or objection to a policy or outcome.",
    "Report": " providing factual accounts, data, or updates on status or progress.",
    "Explain": "Clarifying reasons, methodologies, or justifications for decisions or actions.",
    "Check": "Verifying, auditing, or monitoring compliance and performance.",
    "Review": "Evaluating, assessing, or reconsidering existing policies or results.",
    "Embed": " integrating or institutionalizing practices within a larger system or culture.",
    "Insulate": "Protecting, shielding, or buffering a system/group from external influence or harm."
}

# Prompt Templates
AUDITOR_PROMPT = """
You are an Auditor Agent. Your task is to analyze the provided policy document text.
Identify evidence of the AD-8 categories: {categories}.
For each piece of evidence found, extract:
1. The AD-8 Category (Hook).
2. The exact Quote.
3. A Citation (page number or section).

Return the output as a JSON list of objects.
"""

SCOUT_PROMPT = """
You are a Scout Agent. Search for news and public sentiment regarding the topic: {topic}.
Analyze the sentiment of the found articles.
Return a summary of the dominant narrative frames (NFI-lite) and a list of source URLs.
"""
