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
Carefully look through the following python code and generate a professional and well organized README.md.

1. Project Title (Guess if not specified)
2. Description of what the project does
3. How to run the project
4. A list of dependencies based on the imports

Code:
{codeCollection}
"""

# Safely creates the file
try:
    response = model.generate_content(prompt)
    outputPath = os.path.join(path, "README.mb")
    with open(outputPath, "w") as f:
        f.write(response.text)
    print("Success!")

except Exception as e:
    print("Error!")