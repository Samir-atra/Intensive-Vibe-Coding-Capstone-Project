
import sys
import os
from pathlib import Path

# Add the project root to sys.path
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from research_generator.formatter import compile_latex_to_pdf

if __name__ == "__main__":
    tex_file = "reports/bird_voice_audio_detection_for_rare_birds_preservation.tex"
    print(f"Compiling {tex_file}...")
    result = compile_latex_to_pdf(tex_file)
    print(result)
