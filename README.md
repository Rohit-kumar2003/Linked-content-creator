# Linked-content-creator
Overview

This project generates LinkedIn posts based on a predefined writing style extracted from example posts.

Instead of storing and copying original content, the system analyzes writing patterns and creates a reusable Style DNA that captures:

Tone
Hook patterns
Storytelling structure
CTA style
Paragraph formatting
Persuasion techniques
Content themes

The generated content follows the creator's style while remaining original.

Features
Style DNA Based Generation

The system learns:

Writing tone
Audience targeting
Hook structures
Storytelling framework
CTA patterns

and uses them to generate new LinkedIn content.

LinkedIn Post Generation

Given a topic, the agent generates:

Hook
LinkedIn Post
Image Idea
Hashtags
Streamlit Interface

Simple user interface for:

Entering a topic
Generating content
Downloading generated posts
Local LLM Support

Supports local models through:

Ollama
Gemma 3
Qwen
Llama

No paid API required.

Project Architecture
User Topic
     │
     ▼
Content Generator
     │
     ▼
Style DNA
     │
     ▼
LLM (Gemma 3 / Ollama)
     │
     ▼
LinkedIn Post
     │
     ├── Image Idea
     └── Hashtags
Project Structure
.
├── app.py
├── content_generator.py
├── style_analyser.py
├── style_dna.json
├── requirements.txt
├── post.txt
└── README.md
How Style Learning Works
Step 1

Example LinkedIn posts are analyzed.

Step 2

The Style Analyzer extracts:

{
  "tone": "...",
  "hook_patterns": [],
  "storytelling_framework": "...",
  "cta_style": "...",
  "content_themes": []
}
Step 3

The extracted Style DNA is stored in:

style_dna.json
Step 4

The Content Generator uses the Style DNA to create new LinkedIn posts on any topic.

Installation
Clone Repository
git clone https://github.com/YOUR_USERNAME/nb-media-linkedin-agent.git

cd nb-media-linkedin-agent
Create Virtual Environment
python -m venv venv

Windows:

venv\Scripts\activate

Linux/Mac:

source venv/bin/activate
Install Dependencies
pip install -r requirements.txt
Running the Application
streamlit run app.py

The application will be available at:

http://localhost:8501
Example Workflow
Input
Topic:
AI Agents Replacing Customer Support
Output
HOOK

POST

IMAGE IDEA

HASHTAGS
Technologies Used
Python
Streamlit
Ollama
Gemma 3
JSON
Prompt Engineering
Future Improvements

If given additional development time, the following features would be added:

Auto Research Agent

Automatically discover trending topics from:

Google News
LinkedIn Trends
Startup News

and generate content ideas.

LinkedIn Auto Publishing

Using:

LinkedIn API
OAuth Authentication

The agent could publish content directly to LinkedIn.

Content Calendar

Generate and schedule:

Weekly content
Monthly content plans
Campaign content
Analytics Dashboard

Track:

Engagement
Reach
Post Performance
Best Posting Times
Multi-Agent Workflow

Introduce specialized agents:

Research Agent
Style Agent
Content Agent
Review Agent
Publishing Agent
Assignment Notes

This project intentionally uses a Style DNA approach instead of storing large volumes of original creator content.

Benefits:

Avoids content duplication
Improves content originality
Better scalability
Easier adaptation to multiple creators
