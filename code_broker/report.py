from pathlib import Path

def display_report_in_browser(report_text: str, filename="code_assessment_report.md"):
    """Saves the markdown report to a file without opening in a browser."""
    
    reports_dir = Path("reports")
    reports_dir.mkdir(exist_ok=True)
    file_path = reports_dir / filename
    
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(report_text)
    
    print(f"📄 Report saved to: {file_path}")
    
    return str(file_path)
