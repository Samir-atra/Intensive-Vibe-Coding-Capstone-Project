import sys
import os

# Add the root directory to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../')))

from research_generator.formatter import compile_latex_to_pdf

if __name__ == "__main__":
    tex_file = "reports/paper.tex"
    print(f"Compiling {tex_file}...")
    result = compile_latex_to_pdf(tex_file)
    print(result)
