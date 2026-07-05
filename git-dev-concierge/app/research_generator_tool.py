from pathlib import Path
from typing import Optional
from research_generator.main import generate_research_paper

root_dir = Path(__file__).resolve().parents[2]

def generate_research_paper_tool(topic: str, title: str, author: str = "Samer", repo_path: Optional[str] = None) -> str:
    """Generates a research paper based on the provided repository, topic, and title.

    Args:
        topic: The research topic.
        title: The title of the paper.
        author: The author name (default: "Samer").
        repo_path: Optional absolute path to the repository to analyze.

    Returns:
        A string indicating the result of the generation process.
    """
    try:
        # Assuming docs/ is in the root directory
        notes_dir = str(root_dir / "docs")
        tex_path, pdf_result = generate_research_paper(
            repo_path=repo_path,
            notes_dir=notes_dir,
            topic=topic,
            title=title,
            author=author
        )
        return f"Research paper generation successful: {tex_path}. PDF compilation: {pdf_result}"
    except Exception as e:
        return f"Research paper generation failed: {str(e)}"
