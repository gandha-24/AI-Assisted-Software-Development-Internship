# Accessibility Remediation Progress

| Step | Commit / Category | Static Issues Remaining | Notes |
| :--- | :--- | :---: | :--- |
| Baseline | `site/before/` | 12 | Seeded issues across metadata, landmarks, headings, tables, alt text, forms, links, keyboard, focus, contrast |
| Step 1 | Fix document `lang`, `<title>`, `<header>`, `<main>` | 9 | Resolved `html-has-lang`, `document-title`, `landmark-one-main` |
| Step 2 | Fix heading hierarchy (`<h2>`) and semantic table (`<caption>`, `<thead>`, `<th scope="col">`) | 7 | Resolved `heading-order`, `table-headers` |
| Step 3 | Fix banner `alt`, `<label for="student-email">`, descriptive link text | 4 | Resolved `image-alt`, `label`, `link-name` |
| Step 4 | Fix keyboard `<button>`, `:focus-visible`, WCAG AA contrast | 0 | Resolved `keyboard-operable`, `focus-visible`, both `color-contrast` checks |
