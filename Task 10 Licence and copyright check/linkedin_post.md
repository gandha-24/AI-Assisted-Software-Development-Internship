AI coding tools can sometimes suggest snippets that closely match public repositories, so knowing open-source licences is essential even for interns. This week I wrote a beginner guide comparing MIT, Apache-2.0, BSD-3-Clause, GPL-3.0, AGPL-3.0, LGPL, and CC0, along with a checklist for when not to accept generated code and how to handle attribution.

To put this into practice, I built a small Python CLI tool using importlib.metadata that scans requirements.txt dependencies and flags copyleft or unknown licences. Writing mocked pytest tests immediately caught a regex edge case where LGPLv3 slipped past a strict word boundary.

Reviewing dependencies and tool settings early prevents painful licensing surprises later.

#OpenSource #Python #SoftwareEngineering
