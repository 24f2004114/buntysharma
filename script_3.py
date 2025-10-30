
# Create a .gitignore file for the project
gitignore_content = """# OS generated files
.DS_Store
.DS_Store?
._*
.Spotlight-V100
.Trashes
ehthumbs.db
Thumbs.db

# Editor directories and files
.vscode/
.idea/
*.swp
*.swo
*~

# Logs
*.log
npm-debug.log*

# Temporary files
*.tmp
"""

# Save .gitignore file
with open('.gitignore', 'w', encoding='utf-8') as f:
    f.write(gitignore_content)

print(".gitignore file created successfully!")
