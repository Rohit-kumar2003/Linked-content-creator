import google.generativeai as genai
from config import gemini_token

genai.configure(api_key=gemini_token)

model = genai.GenerativeModel("gemini-2.5-flash")

def analyze_style(posts):

    prompt = f"""
You are an expert LinkedIn writing style analyst.

Analyze the following posts and extract a Style DNA.

Return ONLY valid JSON do not include any other text or quotes.

Required fields:

{{
    "tone": "",
    "target_audience": "",
    "hook_patterns": [],
    "storytelling_framework": "",
    "paragraph_style": "",
    "sentence_style": "",
    "cta_style": "",
    "emoji_usage": "",
    "content_themes": [],
    "persuasion_techniques": []
}}

Posts:

{posts}
"""

    response = model.generate_content(prompt)

    return response.text


with open("post.txt", "r", encoding="utf-8") as f:
    posts = f.read()

style_dna = analyze_style(posts)

with open(
    "style_dna.json",
    "w",
    encoding="utf-8"
) as f:
    f.write(style_dna)