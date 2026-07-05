import os
import re
from typing import Optional

from research_generator.readers import read_repo_code, read_project_notes
from research_generator.models import processing_model, search_model, summarizer, formatter_model
from research_generator.formatter import format_latex_paper, save_latex_paper, compile_latex_to_pdf
from research_generator.plotter import generate_plots_dynamically

def generate_research_paper(
    topic: str,
    title: str,
    author: str,
    notes_dir: str,
    repo_path: Optional[str] = None
):
    """Orchestrates the research paper generation pipeline as an integrated service.
    
    Args:
        topic: The research topic.
        title: The title of the paper.
        author: The author name.
        notes_dir: Directory containing project notes.
        repo_path: Optional path to the code repository.
    """
    
    # 1. Read Inputs
    repo_data = ""
    if repo_path:
        print(f"Reading repository code from: {repo_path}")
        repo_data = read_repo_code(repo_path)
    
    print(f"Reading project notes from: {notes_dir}")
    notes_data = read_project_notes(notes_dir)
    
    combined_context = repo_data + notes_data
    print(f"Read {len(combined_context)} characters of context.")
    
    # 2. Generate Plots
    print("Generating plots...")
    latex_plots = generate_plots_dynamically(combined_context)
    
    # 3. Process Data & Search Literature
    print("Generating Introduction section...")
    intro = processing_model(combined_context, "Introduction")
    print("Generating Methodology section...")
    methodology = processing_model(combined_context, "Methodology")
    print("Generating Results section...")
    results = processing_model(combined_context, "Results")
    
    print("Performing Literature Review and Search...")
    lit_review = search_model(topic, combined_context)
    
    # 4. Summarize
    print("Generating Abstract and Conclusion...")
    summary = summarizer(intro, methodology, results, lit_review)
    abstract = summary["abstract"]
    conclusion = summary["conclusion"]
    
    # 5. Format & Save
    content_dict = {
        "title": title,
        "author": author,
        "abstract": abstract,
        "introduction": intro,
        "methodology": methodology,
        "results": results,
        "related_work": lit_review,
        "discussion": lit_review, # Placeholder
        "conclusion": conclusion,
        "plots": latex_plots
    }
    
    print("Refining content with formatter_model...")
    refined_content = formatter_model(str(content_dict))
    
    print("Formatting LaTeX paper...")
    latex_content = format_latex_paper(content_dict)
    
    # Create a filesystem-safe filename from the title
    safe_title = re.sub(r'[^a-zA-Z0-9]', '_', title).lower()
    filename = f"{safe_title}.tex"
    
    tex_path = save_latex_paper(latex_content, filename)
    print(f"Compiling to PDF...")
    pdf_result = compile_latex_to_pdf(tex_path)
    
    return tex_path, pdf_result
