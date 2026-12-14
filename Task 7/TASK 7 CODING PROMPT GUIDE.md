# Task 7 – Coding Prompt Guide (10 Practical Patterns)

## Why Good Coding Prompts Matter

AI coding assistants do not automatically know your project architecture, preferred tech stack, edge cases, or coding standards. When a prompt is short and vague, the AI has to guess what you want—often resulting in the wrong language, unneeded third-party libraries, broken edge cases, or unwanted edits across unrelated files.

An effective coding prompt removes guesswork by clearly providing:
- **Context:** What you are building and how the code fits into the existing project.
- **Programming language and framework:** Exact versions, libraries, or standard-library preferences (for example, Python 3 with `pathlib`, or React with vanilla CSS).
- **Constraints:** What to avoid or enforce (no external packages, validation rules, error handling).
- **Examples:** Sample inputs and expected outputs so the AI knows the exact contract.
- **Expected output:** Desired return type, format, file structure, or diff style.
- **Scope limitations:** Which files or functions to touch—and which ones must remain untouched.
- **Testing requirements:** Whether to generate unit tests or verification steps.
- **Explanation requirements:** Whether you want a line-by-line walkthrough or a summary of changes.

---

## The 10 Coding Prompt Patterns

### Pattern 1 – Give Clear Context

**Purpose:** Help the AI understand your project type, tech stack, and existing structure before suggesting code. Without project context, AI tools often invent incompatible folder structures or rewrite working code.

**BEFORE:**
```text
Create a login page.
```

**AFTER:**
```text
I'm building a student management website using React and CSS. Create a responsive login page with email and password fields. Follow the existing component structure and do not modify unrelated files.
```

**Why the AFTER prompt is better:** It specifies the domain (student management website), the stack (React and CSS), UI expectations (responsive layout with email and password fields), and an explicit boundary (follow existing structure and leave other files alone).

**Expected AI response or outcome:** A self-contained React component (such as `LoginPage.jsx`) with matching CSS classes for email/password inputs, accessible `<label>` elements, and responsive form styling ready to drop into the existing React layout.

```jsx
// Illustrative expected component structure
export default function LoginPage() {
  return (
    <main className="login-container">
      <form className="login-form">
        <label htmlFor="email">Email</label>
        <input id="email" type="email" required />
        <label htmlFor="password">Password</label>
        <input id="password" type="password" required />
        <button type="submit">Sign In</button>
      </form>
    </main>
  );
}
```

**Practical tip:** Always mention the app type, framework, and existing file naming conventions in the first sentence of your prompt.

---

### Pattern 2 – Specify Language and Framework

**Purpose:** Prevent the AI from guessing a programming language, outdated syntax, or an external library you do not want to install.

**BEFORE:**
```text
Write code to read a file.
```

**AFTER:**
```text
Using Python 3, write a function that reads a UTF-8 text file using pathlib. Handle FileNotFoundError and return the file contents as a string. Include a simple example.
```

**Why the AFTER prompt is better:** It locks in Python 3, specifies `pathlib` (standard library), sets UTF-8 encoding, specifies the exact exception to handle (`FileNotFoundError`), defines the return value (`str`), and asks for a short example.

**Expected AI response or outcome:** A clean Python function using `Path(file_path).read_text(encoding="utf-8")` inside a `try/except FileNotFoundError` block, followed by a brief usage snippet.

```python
from pathlib import Path

def read_text_file(file_path: str) -> str | None:
    try:
        return Path(file_path).read_text(encoding="utf-8")
    except FileNotFoundError:
        print(f"File not found: {file_path}")
        return None
```

**Practical tip:** State exact standard-library modules or framework versions (such as `Python 3`, `pathlib`, `React 18`, or `Express`) whenever multiple ways exist to solve a task.

---

### Pattern 3 – Define Constraints

**Purpose:** Keep generated code lightweight, safe, and aligned with assignment or production rules by stating clear boundaries and failure cases.

**BEFORE:**
```text
Create a calculator.
```

**AFTER:**
```text
Create a calculator using HTML, CSS and vanilla JavaScript. Do not use external libraries. Support addition, subtraction, multiplication and division. Handle division by zero and validate user input.
```

**Why the AFTER prompt is better:** It bans external dependencies, lists the exact four operations required, and requires handling invalid input and division by zero—two classic beginner bugs that vague prompts skip.

**Expected AI response or outcome:** Clean HTML/CSS/JS code with input parsing (`Number()` / `Number.isNaN()`), a check for `divisor === 0` returning a friendly message instead of `Infinity`, and zero npm or CDN packages.

```javascript
function divide(a, b) {
  if (Number.isNaN(a) || Number.isNaN(b)) return "Enter valid numbers.";
  if (b === 0) return "Cannot divide by zero.";
  return a / b;
}
```

**Practical tip:** Write negative constraints explicitly (such as *"Do not use external libraries"* or *"Do not use `eval()`"*).

---

### Pattern 4 – Show Examples and Expected Output

**Purpose:** Eliminate ambiguity about input shape, data types, formatting, and edge-case behaviour by providing concrete sample inputs and outputs.

**BEFORE:**
```text
Create a function to calculate marks.
```

**AFTER:**
```text
Write a Python function that calculates the average of a list of student marks.

Example:
Input: [80, 90, 70]
Expected output: 80

Explain how the calculation works and handle an empty list.
```

**Why the AFTER prompt is better:** Giving `[80, 90, 70] -> 80` immediately clarifies that the function computes the arithmetic mean of a list (not a weighted grade or total sum), while also requiring explicit empty-list handling and an explanation.

**Expected AI response or outcome:** A Python function that checks `if not marks: raise ValueError(...)` (or handles empty lists cleanly), computes `sum(marks) / len(marks)`, and explains the math step by step.

```python
def calculate_average(marks: list[float]) -> float:
    if not marks:
        raise ValueError("Marks list cannot be empty.")
    return sum(marks) / len(marks)
```

**Practical tip:** Including even one normal example and one edge case (`[]`) cuts misunderstanding in half.

---

### Pattern 5 – Limit the Scope

**Purpose:** Stop AI coding agents from making sweeping, risky edits across files you did not ask to change.

**BEFORE:**
```text
Improve my entire website.
```

**AFTER:**
```text
Only improve the mobile navigation menu in the existing React project. Do not change the header design, routes, desktop layout or unrelated components. Explain the files you modified.
```

**Why the AFTER prompt is better:** It targets one specific UI element (mobile navigation menu), explicitly protects four areas from accidental edits (header design, routes, desktop layout, unrelated components), and requires a clear summary of changed files.

**Expected AI response or outcome:** Focused changes limited to the mobile menu component and responsive media query (e.g., adding a hamburger toggle button with `aria-expanded`), leaving routing and desktop styles untouched.

**Practical tip:** When working in an existing repository, always list both what should change and what must **not** be touched.

---

### Pattern 6 – Ask for Code Explanations

**Purpose:** Use AI as a learning tool rather than a copy-paste machine so you actually understand unfamiliar code before accepting it.

**BEFORE:**
```text
Explain this code.
```

**AFTER:**
```text
Explain this Python function line by line in beginner-friendly language. Describe each variable, condition and loop. Include a small example showing how the function executes. Do not skip any important logic.
```

**Why the AFTER prompt is better:** Asking for a line-by-line, beginner-friendly walkthrough with variable/condition/loop explanations and a traced example prevents high-level one-sentence summaries that gloss over tricky logic.

**Expected AI response or outcome:** A structured breakdown explaining each line, what variables hold at each step, when `if`/`for` blocks trigger, and a step-by-step trace on a small input like `[5, 3, 2]`.

**Practical tip:** Ask the AI to trace the code on a 3-item sample input—walking through real values exposes logic you might otherwise miss.

---

### Pattern 7 – Ask for Unit Tests

**Purpose:** Generate focused, runnable tests using your chosen test framework without accidentally altering the original source code.

**BEFORE:**
```text
Write tests for my code.
```

**AFTER:**
```text
Using Python's unittest framework, write unit tests for this function. Cover normal input, empty input, invalid input, boundary values and edge cases. Explain what each test checks. Do not modify the original function.
```

**Why the AFTER prompt is better:** It specifies `unittest` (built-in standard library), names five concrete test categories to cover, asks for an explanation per test, and protects the original implementation from silent rewrites.

**Expected AI response or outcome:** A `unittest.TestCase` class with distinct, descriptively named methods (`test_normal_input`, `test_empty_list`, `test_invalid_type`, etc.) using `assertEqual`, `assertAlmostEqual`, and `assertRaises`.

```python
import unittest
from marks_calculator import calculate_average

class TestMarks(unittest.TestCase):
    def test_empty_list_raises_value_error(self):
        with self.assertRaises(ValueError):
            calculate_average([])
```

**Practical tip:** Always review AI-generated tests afterward to spot missing edge cases (such as `bool` values in Python or floating-point precision).

---

### Pattern 8 – Debug Using Exact Errors

**Purpose:** Give the AI real diagnostic evidence (exact traceback, expected behaviour, actual behaviour) instead of forcing it to guess what failed.

**BEFORE:**
```text
Fix my error.
```

**AFTER:**
```text
I'm using Python 3. The following code produces this exact error: [paste error].

Expected behaviour: [describe expected result].

Actual behaviour: [describe what happened].

Identify the root cause, suggest the smallest safe fix, explain why it works and provide a verification test. Do not rewrite unrelated code.
```

**Why the AFTER prompt is better:** Supplying the exact error message, expected result, and actual behaviour lets the AI pinpoint the root cause directly, while asking for the *smallest safe fix* and a verification test prevents unnecessary rewrites.

**Expected AI response or outcome:** Clear identification of the failing line (e.g., `ValueError: could not convert string to float: 'abc'`), a targeted `try/except ValueError` fix, a short explanation, and a test case proving invalid input is handled gracefully.

**Practical tip:** Never summarize an error as *"it crashed"*—always paste the exact error message and line number.

---

### Pattern 9 – Request Safe, Incremental Refactoring

**Purpose:** Improve readability or maintainability in small, verifiable steps without breaking existing functionality.

**BEFORE:**
```text
Make my code better.
```

**AFTER:**
```text
Refactor only the calculate_average() function in this Python file. Preserve existing behaviour and function signatures. Make one small change at a time, run the existing tests after each change, and explain every modification. Do not change unrelated files.
```

**Why the AFTER prompt is better:** "Make my code better" invites risky rewrites and API changes. Specifying the exact function, preserving its signature and behaviour, requiring incremental test runs, and restricting file edits keeps refactoring safe.

**Expected AI response or outcome:** Small, targeted improvements (such as extracting a clear validation helper or improving variable names) with passing test confirmations after each step and no breaking signature changes.

**Practical tip:** Never refactor without tests—and ask the AI to keep function names and parameters unchanged unless you specifically want a new API.

---

### Pattern 10 – Ask for Security Reviews

**Purpose:** Guide the AI to inspect specific security risks systematically and report evidence instead of giving a generic *"looks good"* answer.

**BEFORE:**
```text
Check if my code is secure.
```

**AFTER:**
```text
Review this code for security issues. Check for SQL injection, insecure password handling, exposed secrets, missing input validation and unsafe error handling. For each issue, identify the affected code, explain the risk and suggest a minimal fix. Do not claim the code is secure without evidence.
```

**Why the AFTER prompt is better:** It names five concrete vulnerability classes (aligned with common web/API risks), demands exact code references and risk explanations, and forbids false reassurance without evidence.

**Expected AI response or outcome:** A structured list of findings citing affected lines (for instance, string-concatenated SQL queries or raw `password` storage), why each issue is risky, and minimal fixes (such as parameterized queries and password hashing).

**Practical tip:** Always treat AI security reviews as a first pass—verify fixes against official security references such as OWASP.

---

## Before-and-After Comparison

| Comparison Dimension | Weak Prompt (`BEFORE`) | Improved Prompt (`AFTER`) |
| :--- | :--- | :--- |
| **Context** | Missing; AI guesses project type and file structure | Clearly states project purpose, stack, and existing structure |
| **Technical Details** | Language, version, or libraries left unspecified | Specifies exact language, standard library, or framework |
| **Scope** | Broad (`"entire website"`, `"make better"`) | Limited to one component, function, or file |
| **Constraints** | None; may pull in heavy libraries or unsafe patterns | Lists exact rules and disallowed libraries/patterns |
| **Examples** | No sample inputs or outputs provided | Includes realistic sample inputs and expected outputs |
| **Testing** | Tests rarely included or wrong framework used | Requests specific test framework and edge-case coverage |
| **Explanation** | Often skipped or overly brief | Requests line-by-line or per-change explanation |
| **Security** | Vague `"is it secure?"` invites false reassurance | Names exact risk areas and requires code evidence |

**Why vague prompts produce vague or incorrect results:** Large language models predict plausible answers based on the details in your prompt. When context, constraints, and examples are missing, the model fills in those gaps with generic defaults—leading to wrong frameworks, missing error handling, out-of-scope edits, or subtle logic errors.

---

## Reusable Prompt-Writing Checklist

Use this checklist before sending a coding prompt to an AI assistant:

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

## Security and Licensing Guidance

When writing prompts and reviewing AI-generated code, always follow these practices:

- **Never paste secrets into prompts:** Do not share API keys, database passwords, access tokens, `.env` secrets, or private credentials in AI chats.
- **Use dummy or public data:** Replace real user emails, phone numbers, and confidential company records with synthetic sample data.
- **Inspect for common vulnerabilities:** Always check AI-generated backend and web code for SQL injection (use parameterized queries instead of string formatting), insecure password handling (hash passwords with strong algorithms like bcrypt/Argon2, never plain text), missing input validation, and exposed stack traces. Refer to the **[OWASP Top Ten](https://owasp.org/www-project-top-ten/)** for standard web security risks.
- **Understand every line before accepting:** Never merge AI-generated code that you cannot explain in plain English.
- **Check licensing and public-code settings:** Review your AI coding tool's privacy, model-training opt-out, and duplicate/public-code matching settings before using it on internship or open-source projects.
- **Verify locally before integrating:** Run linters, manual checks, and unit tests on every AI-generated snippet before committing it to your repository.
