# Beginner's Guide to Open-Source Licences, Attribution, and AI-Generated Code

> **Educational Disclaimer:** This guide is for general software engineering education only. It is **not legal advice**. Always consult your team lead or legal counsel for company policy and licensing decisions.

---

## 1. Why AI Coding Suggestions Can Resemble Public Code

AI coding assistants are trained on vast amounts of source code, including public open-source repositories. Most of the time, they generate new combinations of standard syntax and common patterns. Occasionally, however, when a prompt asks for a well-known algorithm, boilerplate helper, or specific API sequence, an AI assistant can output code that closely matches—or is identical to—an existing public repository.

This matters because public code is **not automatically free of conditions**. Every open-source project is governed by a licence chosen by its authors. Copying licensed code into a project without following that licence's rules can create copyright violations, force a company to open-source proprietary code (under strong copyleft licences), or violate client contracts. Treating AI output as "automatically public domain" is a common beginner mistake.

---

## 2. GitHub Copilot's "Suggestions Matching Public Code" Setting

GitHub Copilot includes a built-in policy setting called **Suggestions matching public code** (documented in [GitHub Copilot Docs](https://docs.github.com/en/copilot)).

### What the Two Options Do
- **Block:** GitHub Copilot compares proposed code completions (along with roughly 150 characters of surrounding context) against public code hosted on GitHub. If a suggestion matches or closely resembles public code, it is suppressed and never shown in your editor.
- **Allow:** Copilot displays matching suggestions normally. In supported IDEs, it can also provide **code references** so you can inspect the matching public repositories and review their open-source licences before deciding whether to use the snippet.

### Where to Find It
- **Individual accounts:** Click your GitHub profile picture → **Settings** → **Copilot** → **Suggestions matching public code** → choose **Allow** or **Block** → save.
- **Organization / Enterprise accounts:** The setting is managed centrally by administrators under **Organization Settings → Copilot → Policies** and may appear locked in personal settings.

For internships or company work, **Block** is often the safest default unless your team explicitly wants code-referencing enabled to inspect and attribute open-source matches properly.

---

## 3. Open-Source Licence Comparison Table

Not all open-source licences work the same way. The table below summarizes common licences you will see in Python, JavaScript, and GitHub repositories:

| Licence | Key Permissions | Key Obligations | Closed-Source Commercial Risk |
| :--- | :--- | :--- | :--- |
| **MIT** | Use, copy, modify, merge, publish, distribute, sell | Keep original copyright notice and licence text | **Low** — Permissive; widely allowed in proprietary products with attribution |
| **Apache-2.0** | Commercial use, modification, distribution, explicit patent grant | Keep copyright/licence text, preserve `NOTICE` file if present, mark modified files | **Low** — Permissive and adds patent protection; remember to carry over `NOTICE` |
| **BSD-3-Clause** | Commercial use, modification, redistribution | Keep copyright notice, conditions, and disclaimer; do not use author names to endorse derived products | **Low** — Permissive; avoid implying endorsement by original authors |
| **GPL-3.0** | Use, study, modify, distribute | Strong copyleft: distributed combined/derivative software must be licensed under GPL-3.0 with full source code made available | **High** — Linking or embedding GPL code in a proprietary distributed app can require releasing your product's source |
| **AGPL-3.0** | Use, study, modify, distribute | Strongest copyleft: even network/SaaS users interacting over a web service must be able to access the full modified source | **Very High** — Triggers source-disclosure obligations for hosted web apps and APIs, not just downloaded binaries |
| **LGPL** | Use, modify, distribute | Weak copyleft: modifications to the LGPL library itself must stay LGPL, while proprietary code can dynamically link to it under conditions | **Medium** — Must allow users to relink/replace the LGPL library; static bundling or copying code snippets requires extra care |
| **CC0 / Unlicense** | Public-domain dedication / waiver | No attribution legally required (though crediting sources is still good practice) | **Low** — Dedicated to the public domain, though some companies prefer explicit MIT/Apache-2.0 grants |

---

## 4. Proper Attribution: What to Keep

When you reuse permissive open-source packages or snippets (such as MIT, Apache-2.0, or BSD-3-Clause), keep these items in your repository (for example, in `THIRD_PARTY_NOTICES.md` or `LICENSE`):

1. **Copyright notice:** The year(s) and original author/organization name.
2. **Full licence text:** The exact wording of the MIT, BSD, or Apache licence.
3. **`NOTICE` file contents:** Required for Apache-2.0 projects whenever the upstream repository includes a `NOTICE` file.

### Example Attribution Block

```text
Third-Party Notice
Component: Example Helper Library (v1.2.0)
Source: https://github.com/example-org/example-helper
License: MIT
Copyright (c) 2024 Example Org Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction... [include full MIT text]
```

---

## 5. When You Must NOT Use AI-Generated Code

Use this checklist before accepting any AI suggestion into your codebase:

- [ ] **Unknown origin matching GPL/AGPL code:** Do not paste code that resembles a non-trivial public implementation whose licence is GPL, AGPL, or missing/unknown.
- [ ] **Code you cannot explain:** If you do not understand how a function works, its edge cases, or its side effects, do not commit it.
- [ ] **Client or employer policy forbids AI:** Stop immediately if a client contract, school assignment, or company policy prohibits AI-generated code on that project.
- [ ] **Secrets or personal data appear:** Never keep or submit code containing API keys, passwords, tokens, real customer emails, or private database dumps.
- [ ] **Licence conflicts with your project:** Do not mix code under incompatible licences (such as pasting AGPL snippets into an MIT or closed-source corporate repo).

---

## 6. What to Do If a Suggestion Looks Copied

If an AI assistant suggests a long block that looks lifted from a specific open-source project, tutorial, or proprietary snippet:

1. **Pause and reject the snippet** instead of blindly pressing Tab.
2. **Check code references or search** if your IDE provides a match link, or inspect the licence of the original repository.
3. **Rewrite from scratch cleanly:** Understand the underlying concept, close the copied snippet, and write a clean, small implementation using your own structure and variable names—or replace it by installing a properly licensed package from PyPI/npm and tracking its licence.
4. **Add attribution if required:** If your team approves reusing a permissively licensed snippet, document its source URL, copyright, and licence in `THIRD_PARTY_NOTICES.md`.
5. **Ask your mentor/team lead** whenever licence compatibility is unclear.

---

## 7. Practical Dependency Checking

Even if every line you write is original, `pip install` packages bring their own transitive dependencies. Always inspect `requirements.txt` and installed package metadata before shipping a project so unexpected copyleft (`GPL`/`AGPL`/`LGPL`) or `"Unknown"` licences are caught early.
