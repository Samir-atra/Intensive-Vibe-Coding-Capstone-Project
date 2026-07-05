from google.genai import Client
import re
import os

client = Client()
MODEL_NAME = 'models/gemma-4-31b-it'

def get_citation_keys():
    """Extracts citation keys from the references.bib file."""
    try:
        with open("templates/references.bib", "r", encoding="utf-8") as f:
            content = f.read()
        keys = re.findall(r'@[a-zA-Z]+\{([a-zA-Z0-9_:-]+),', content)
        return ", ".join(keys)
    except FileNotFoundError:
        return ""

def append_to_bib(bib_entry: str):
    """Appends a new BibTeX entry to the references.bib file."""
    with open("templates/references.bib", "a", encoding="utf-8") as f:
        f.write("\n\n" + bib_entry)

def processing_model(context: str, section_type: str) -> str:
    """Processes project data to generate specific paper sections."""
    prompt = f"Generate ONLY the academic content for the '{section_type}' section of a research paper based on the following project data/context:\n\n{context}\n\nDo NOT include headers, titles, or meta-commentary. Use LaTeX `\\subsection{{...}}` for subsections. Use LaTeX `\\cite{{key}}` ONLY with these keys: {get_citation_keys()}."
    response = client.models.generate_content(model=MODEL_NAME, contents=prompt)
    return response.text

def search_model(topic: str, context: str) -> str:
    """Searches for academic references, updates references.bib, and generates literature review/discussion."""
    # 1. Search for references (Simulated search)
    search_prompt = f"Find 10 relevant academic references for the topic '{topic}' and return them in valid BibTeX format. Do NOT include anything other than the BibTeX entries."
    response = client.models.generate_content(model=MODEL_NAME, contents=search_prompt)
    bib_entries = response.text
    
    # 2. Append to bib file
    append_to_bib(bib_entries)
    
    # 3. Generate Literature Review/Discussion
    prompt = f"Perform a comprehensive literature review and generate discussion points for the topic: '{topic}'. Consider the project context: {context}. Use LaTeX `\\subsection{{...}}` formatting. Use LaTeX `\\cite{{key}}`. You MUST ONLY use the following citation keys: {get_citation_keys()}. Generate ONLY the section content, NO meta-commentary."
    response = client.models.generate_content(model=MODEL_NAME, contents=prompt)
    return response.text

def summarizer(intro: str, method: str, results: str, lit_review: str) -> dict:
    """Generates Abstract and Conclusion."""
    prompt_abstract = f"Based on: Intro: {intro}, Method: {method}, Results: {results}, Lit Review: {lit_review}. Generate a concise Abstract. ONLY return the abstract text."
    abstract = client.models.generate_content(model=MODEL_NAME, contents=prompt_abstract).text
    
    prompt_conclusion = f"Based on: Intro: {intro}, Method: {method}, Results: {results}, Lit Review: {lit_review}. Generate a concise Conclusion. ONLY return the conclusion text."
    conclusion = client.models.generate_content(model=MODEL_NAME, contents=prompt_conclusion).text
    
    return {"abstract": abstract, "conclusion": conclusion}

def plotter_model(data: str) -> str:
    """Uses LLM to plan/generate LaTeX for plots."""
    prompt = f"Given project data, suggest LaTeX code to generate visualizations/plots to include in a research paper. Suggest plot types and caption details. ONLY return the LaTeX code block:\n\n{data}"
    response = client.models.generate_content(model=MODEL_NAME, contents=prompt)
    return response.text

def formatter_model(content_dict: dict) -> str:
    """Uses LLM to refine and format the final LaTeX content."""
    prompt = f"Review and refine the following LaTeX research paper sections for academic tone and flow. ONLY return the refined content:\n\n{content_dict}"
    response = client.models.generate_content(model=MODEL_NAME, contents=prompt)
    return response.text
