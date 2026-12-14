# Task 7 – Additional Practical Prompt Examples

This document provides five reusable before-and-after prompt examples covering web UI, JavaScript debugging, Python APIs, web performance, and application security.

---

## 1. Creating a Responsive Website Component

### Weak Prompt
```text
Make a card for my website.
```

### Improved Prompt
```text
I'm building a course catalog page using semantic HTML5 and vanilla CSS (no frameworks).
Create a reusable responsive course card component with:
- A 16:9 placeholder image container
- Course title, short 2-line description, and difficulty badge ("Beginner", "Intermediate")
- A "View Course" link styled as a button

Constraints:
- Use CSS Flexbox or Grid and relative units (rem/%)
- Do not use Bootstrap, Tailwind, or JavaScript
- Ensure accessible color contrast and keyboard focus outlines
```

### Expected Result
Clean HTML (`<article class="course-card">`) paired with responsive CSS using Flexbox/Grid, `:focus-visible` outlines, and zero external CSS libraries.

---

## 2. Fixing a JavaScript Error

### Weak Prompt
```text
My JavaScript button isn't working, fix it.
```

### Improved Prompt
```text
I'm building a vanilla JavaScript task filter in the browser (no frameworks).
When the page loads, clicking the "Filter Active" button throws this exact console error:
TypeError: Cannot read properties of null (reading 'addEventListener') at app.js:12

Relevant code (app.js lines 1–15):
[paste lines 1–15]

HTML snippet:
[paste script tag and button element]

Expected behaviour: Clicking "Filter Active" runs filterActiveTasks() without errors.
Actual behaviour: Crashes on load before any click happens.

Explain the root cause (for example, script loading order vs. selector mismatch), provide the smallest safe fix, and suggest how to verify it in browser DevTools.
```

### Expected Result
The AI identifies that `document.querySelector(...)` returned `null` (for example, because `<script src="app.js">` ran in `<head>` before the DOM loaded or the ID did not match), suggests adding `defer` or wrapping inside `DOMContentLoaded` (plus a null guard), and gives a quick DevTools check.

---

## 3. Creating a Python API

### Weak Prompt
```text
Write a Python API for tasks.
```

### Improved Prompt
```text
Using Python 3 and FastAPI, create a single-file starter API (`app.py`) for managing study tasks in memory (a Python list—do not set up a database).

Requirements:
- GET /tasks -> returns all tasks (HTTP 200)
- POST /tasks -> accepts JSON {"title": str}, rejects empty titles with HTTP 400 or 422, and returns the created task with HTTP 201
- Use Pydantic for request validation and type hints throughout
- Include the exact uvicorn command to run locally and a sample curl/JSON request

Scope: Keep everything in `app.py` and do not add authentication yet.
```

### Expected Result
A well-typed FastAPI file with a Pydantic `TaskCreate` model (`min_length=1` / whitespace validation), `GET /tasks` and `POST /tasks` endpoints returning proper HTTP status codes, and runnable `uvicorn app:app --reload` instructions.

---

## 4. Optimising Website Performance

### Weak Prompt
```text
Make my website faster.
```

### Improved Prompt
```text
I have a static portfolio website (index.html, styles.css, main.js) with 12 high-resolution PNG photos on the landing page. Lighthouse reports slow Largest Contentful Paint (LCP) and layout shifts (CLS).

Constraints:
- Only suggest changes to HTML image attributes, loading strategy, and CSS layout rules
- Do not migrate to a JavaScript framework or add a bundler

For each recommendation:
1. Show the exact BEFORE and AFTER HTML/CSS snippet
2. Explain why it improves LCP or CLS
3. Explain how to verify the improvement in Chrome DevTools / Lighthouse
```

### Expected Result
Targeted, framework-free improvements such as adding explicit `width` and `height` attributes (to prevent CLS), `loading="lazy"` on below-the-fold images, `fetchpriority="high"` on the hero image, and modern image formats (`WebP`/`AVIF`), with clear instructions to re-run Lighthouse.

---

## 5. Reviewing Application Security

### Weak Prompt
```text
Check if my login backend is safe.
```

### Improved Prompt
```text
Review this Python Flask login route for security vulnerabilities, referencing OWASP Top Ten risks where relevant.

Specifically check for:
1. SQL injection in database queries
2. Plain-text or weak password verification
3. Hardcoded secret keys or credentials
4. Missing input validation or overly detailed error messages returned to the client

Code to review:
[paste route code with dummy placeholder config]

For each issue found:
- Quote the affected line(s)
- Explain the security risk in beginner-friendly terms
- Provide the minimal secure replacement (for example, parameterized SQL and password hashing)

Do not assume the rest of the application is secure without inspecting it.
```

### Expected Result
A structured security report pointing out specific issues (such as f-string SQL queries, `==` password comparison, or `app.secret_key = "dev123"`), explaining the real-world impact, and showing minimal fixes like parameterized queries (`?` / `%s`), `werkzeug.security.check_password_hash` / `bcrypt`, and environment variables (`os.environ`).
