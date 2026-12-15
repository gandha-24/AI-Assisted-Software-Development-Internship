I built a small Flask Bookshelf API with pytest tests and used AI to write a first-draft README, then audited every single line against the working code.

Comparing the AI draft with reality caught seven believable mistakes: a wrong port, a nonexistent PUT endpoint, wrong HTTP status codes for POST and DELETE, deprecated Flask environment variables, bash-only commands, and missing virtual environment installation steps.

To verify the corrected README and API documentation, I wrote a PowerShell script that clones the repository into a temporary folder, creates a new virtual environment, runs all 11 tests, starts the server, and queries GET /books.

Reviewing AI docs against real execution turns plausible guesses into reliable documentation.

#Python #APIDocumentation #SoftwareEngineering
