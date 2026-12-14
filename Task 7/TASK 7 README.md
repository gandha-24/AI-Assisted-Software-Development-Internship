**Definition of Done:** Create a practical, beginner-friendly coding prompt guide with 10 before-and-after prompt patterns, 5 additional reusable coding examples, a comparison table, a reusable checklist, and OWASP-backed security guidance inside `Task 7/`.

# Task 7 – Write Good Coding Prompts

## Task Overview

AI coding assistants work best when developers give clear, structured instructions. This task explores how turning vague requests into well-scoped, context-rich prompts improves code quality, reduces bugs, protects unrelated files, and helps interns learn rather than blindly copy-paste code.

---

## Objective

Produce a practical reference guide containing **10 core coding prompt patterns** (each with a weak `BEFORE` prompt, an improved `AFTER` prompt, reasoning, example outcome, and practical tip) plus **5 additional reusable examples** across Python, JavaScript, and web development.

---

## The 10 Prompt Patterns

1. **Give Clear Context** — Share project purpose, tech stack, and structure before asking for code.
2. **Specify Language and Framework** — Lock in exact versions and standard libraries (e.g., Python 3 + `pathlib`).
3. **Define Constraints** — State rules, validation needs, and disallowed external libraries.
4. **Show Examples and Expected Output** — Include concrete sample inputs and expected outputs.
5. **Limit the Scope** — Specify which component/file to modify and what must remain untouched.
6. **Ask for Code Explanations** — Request line-by-line explanations and value traces for learning.
7. **Ask for Unit Tests** — Specify the test framework, edge cases, and protect the original function.
8. **Debug Using Exact Errors** — Provide the exact error message, expected behaviour, and actual behaviour.
9. **Request Safe, Incremental Refactoring** — Refactor one function at a time while preserving signatures and running tests.
10. **Ask for Security Reviews** — Check specific vulnerability classes (SQL injection, secrets, password handling, validation) with evidence.

---

## Task Documents

- **Main Guide (10 Patterns, Comparison, Checklist & Security):** [`TASK 7 CODING PROMPT GUIDE.md`](./TASK%207%20CODING%20PROMPT%20GUIDE.md)
- **5 Additional Reusable Examples:** [`TASK 7 PROMPT EXAMPLES.md`](./TASK%207%20PROMPT%20EXAMPLES.md)

---

## Before-and-After Comparison

| Dimension | Weak Prompt (`BEFORE`) | Improved Prompt (`AFTER`) |
| :--- | :--- | :--- |
| **Context** | Missing project details | Explains app, stack, and existing structure |
| **Technical Details** | Unclear language or tools | Names exact language, framework, or module |
| **Scope** | Broad and risky | Narrowed to specific files or functions |
| **Constraints** | None stated | States disallowed libraries and edge-case rules |
| **Examples** | No sample inputs/outputs | Gives sample input and expected result |
| **Testing** | Tests often omitted | Specifies framework and edge cases to test |
| **Explanation** | High-level or skipped | Requests step-by-step explanations |
| **Security** | Vague `"is it secure?"` | Targets concrete vulnerability checks with evidence |

Vague prompts leave critical decisions up to guesswork, which frequently results in incompatible libraries, skipped error handling, or unintended changes across unrelated files.

---

## Prompt-Writing Checklist

- [ ] Did I explain the project context?
- [ ] Did I specify the language and framework?
- [ ] Did I explain the expected behaviour?
- [ ] Did I provide sample input and output?
- [ ] Did I set clear constraints?
- [ ] Did I limit the scope?
- [ ] Did I request tests?
- [ ] Did I request an explanation?
- [ ] Did I consider security?
- [ ] Did I review and verify the AI response?

---

## Security Considerations

- Never paste API keys, passwords, tokens, or personal user data into prompts—use synthetic sample values.
- Inspect AI-generated code for common vulnerabilities (SQL injection, plain-text passwords, missing validation, unsafe error messages) using the **[OWASP Top Ten](https://owasp.org/www-project-top-ten/)** as a reference.
- Do not accept code you cannot explain, check your AI tool's privacy/public-code settings, and test generated code locally before integrating it.

---

## What I Learned

- Clear prompts save debugging time by preventing wrong languages, unnecessary libraries, and accidental edits to unrelated files.
- Providing one concrete input/output example and stating constraints (such as empty-list or zero-division handling) makes AI outputs far more accurate.
- Asking AI for explanations, tests, and targeted security checks turns it into a reliable learning partner rather than a blind code generator.

---

## AI Usage Disclosure

An AI assistant helped structure and draft the 10 coding prompt patterns and 5 additional practical examples in [`TASK 7 CODING PROMPT GUIDE.md`](./TASK%207%20CODING%20PROMPT%20GUIDE.md) and [`TASK 7 PROMPT EXAMPLES.md`](./TASK%207%20PROMPT%20EXAMPLES.md). Code snippets in this guide are illustrative examples demonstrating expected prompt outcomes rather than an executed standalone application.

---

## Screenshot

> **Manual Capture Required:** Open [`TASK 7 CODING PROMPT GUIDE.md`](./TASK%207%20CODING%20PROMPT%20GUIDE.md) in VS Code Markdown Preview (or on GitHub) showing a prompt pattern heading, BEFORE/AFTER prompts, and comparison table, press **`Win + Shift + S`** (or use Windows Snipping Tool), and save it as `Task 7/assets/task7-prompt-guide.png`.

![Task 7 Coding Prompt Guide](./assets/task7-prompt-guide.png)
