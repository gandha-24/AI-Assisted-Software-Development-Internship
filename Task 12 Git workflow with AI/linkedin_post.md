I practiced a complete Git feature-branch workflow for a Python todo CLI, pairing AI drafting with strict human review before merging.

On a separate branch, I built priority support, priority validation, and a case-insensitive search command across small commits, running pytest before every single commit. Reviewing the AI-suggested commit messages and pull request draft caught exaggerated claims like priority sorting, SQLite storage, and regex search that were never actually implemented.

After fixing every message to match the real diff, I merged with git merge --no-ff and documented why the developer who clicks merge owns every line of code.

#Git #Python #SoftwareEngineering
