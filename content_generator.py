import json
import ollama


def load_style_dna():

    with open(
        "style_dna.json",
        "r",
        encoding="utf-8"
    ) as f:

        return json.load(f)


def generate_post(topic):

    style_dna = load_style_dna()

    prompt = f"""
You are an expert LinkedIn ghostwriter.

Use the following Style DNA.

STYLE DNA:
{json.dumps(style_dna, indent=2)}

TOPIC:
{topic}

Requirements:

- Strong hook
- Short paragraphs
- Founder style storytelling
- Use bullets where needed
- Educational
- End with engagement question

Output:

HOOK

POST

IMAGE IDEA

HASHTAGS
"""

    response = ollama.chat(
        model="gemma3:1b ",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]
# import json
# import google.generativeai as genai

# from config import gemini_token

# genai.configure(api_key=gemini_token)

# model = genai.GenerativeModel(
#     "gemini-2.5-flash"
# )


# def load_style_dna():

#     with open(
#         "style_dna.json",
#         "r",
#         encoding="utf-8"
#     ) as f:

#         return json.load(f)


# def generate_post(topic):

#     style_dna = load_style_dna()

#     prompt = f"""
# You are an expert LinkedIn ghostwriter.

# Use the following Style DNA exactly.

# STYLE DNA:
# {json.dumps(style_dna, indent=2)}

# TOPIC:
# {topic}

# Requirements:

# - Strong hook
# - Short paragraphs
# - Founder style storytelling
# - Use numbers/bullets when appropriate
# - Educational and engaging
# - End with a question CTA

# Output format:

# HOOK

# POST

# IMAGE IDEA

# HASHTAGS
# """

#     response = model.generate_content(prompt)

#     return response.text