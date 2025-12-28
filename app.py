# Imported libraries
import os
import sys
from dotenv import load_dotenv
import google.generativeai as ai
import easygui

# Setup
load_dotenv()
ai.configure(api_key=os.getenv("AI_KEY"))
model = ai.GenerativeModel("gemini-2.5-flash")

# File start
path = easygui.diropenbox()
if not path: sys.exit()

# Loops through files
codeCollection = ""
for root, dirs, files in os.walk(path):
    dirs[:] = [d for d in dirs if not d.startswith(".") and d != "__pycache__"]
    for file in files:
        if not file.endswith(".py"): continue
        filePath = os.path.join(root, file)
        with open(filePath, "r", encoding="utf-8") as f:
            codeCollection += f"\n-- File: {file} --\n{f.read()}"

# Creates the readme
prompt = f"""
Act as a Senior Developer Advocate. Analyze the following Python codebase and generate a high-quality GitHub README.md.

The README must include the following sections in this order:

1.  **Title & Badges**: Create a catchy title. Below it, add 2-3 Markdown badges (Shields.io style) for "Python 3.x", "Gemini API", and "MIT License".
2.  **Project Overview**: A compelling 2-3 sentence pitch. What problem does this solve? (Focus on automating documentation).
3.  **Key Features**: A bulleted list of the technical highlights (e.g., "Recursive Directory Scanning", "Context-Aware AI Generation", "Token Optimization").
4.  **Installation & Usage**: Clear, step-by-step instructions (clone, pip install, setup .env, run).
5.  **Technical Architecture**: Briefly explain how the script works (e.g., "The `Walker` module traverses the tree...", "The `Generator` sends context to Gemini...").
6.  **Future Roadmap**: List 2-3 planned features (e.g., "Add support for Java/C++", "GUI for selecting output path", "CI/CD Integration").
7.  **Contributing**: A standard line about how to contribute.

Code to Analyze:
{codeCollection}
"""

# Safely creates the file
try:
    response = model.generate_content(prompt)
    outputPath = os.path.join(path, "README.mb")
    with open(outputPath, "w", encoding="utf-8") as f:
        f.write(response.text)
    print(f"Success! {outputPath}")

except Exception as e:
    print(f"Error! {e}")