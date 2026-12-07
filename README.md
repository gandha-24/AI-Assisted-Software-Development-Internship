
# Level 1 – AI Coding Tools Landscape

This task compares five popular AI coding tools based on their capabilities, student pricing, privacy settings, and practical uses.

## Introduction

AI coding assistants are software development tools powered by large language models (LLMs) that help programmers write, understand, debug, and test code faster. They integrate into code editors, terminals, and cloud development workflows.

Developers use AI coding assistants to:

- Speed up repetitive boilerplate coding and syntax lookups.
- Understand unfamiliar codebases, error messages, and libraries.
- Generate unit tests, refactor code, and automate multi-step development tasks.

---

## Tool Analysis

### 1. GitHub Copilot

#### Overview

- **Developer / Company:** GitHub (Microsoft)
- **Main Purpose:** General-purpose AI coding assistant built directly into popular IDEs and the GitHub platform.
- **How It Helps Developers:** Provides real-time code suggestions while typing, answers questions inside the editor or browser, reviews pull requests, and executes multi-step coding tasks via cloud and IDE agents.

#### Working Capabilities

- **Autocomplete (Supported):** Suggests inline ghost text and next-edit code predictions as you type.
  - *Example:* Typing `def calculate_average(numbers):` in Python prompts Copilot to suggest an implementation.

- **Chat (Supported):** Offers a conversational panel inside supported IDEs, on GitHub.com, and in GitHub Mobile.
  - *Example:* Highlighting a failing SQL query and asking Copilot Chat why it returns duplicate rows.

- **Agent (Supported):** Supports Agent Mode in the IDE and an autonomous coding agent on GitHub that can plan changes, edit multiple files, run terminal commands or tests, and open pull requests.
  - *Example:* Asking Copilot Agent Mode to add input validation across multiple API route files and run the existing test suite.

#### Student Pricing

- **Free Plan:** Copilot Free ($0/month) provides limited monthly chat and agent interactions and approximately 2,000 code completions.
- **Student Discount:** Copilot Student ($0/month) gives verified students free access to Pro-level features through GitHub Education.
- **Paid Subscription Prices:**
  - Copilot Pro: $10/month.
  - Copilot Pro+: $39/month.
  - Copilot Max: $100/month.
  - Copilot Business: $19/user/month.
  - Copilot Enterprise: $39/user/month.
- **Student Eligibility:** Requires current enrollment at an accredited educational institution and verification through GitHub Education.
- **Availability in India:** Eligible students in India can claim Copilot Student for free through GitHub Education.

#### Privacy and Security

- **Code and Prompt Data Handling:** Prompts, surrounding code context, and suggestions are transmitted securely to GitHub's AI backend for processing.
- **AI Model Training Policies:** Individual consumer tiers may use interaction data for model training unless users opt out. Business and Enterprise accounts have contractual protections.
- **Privacy Settings:** Controls for model training and blocking suggestions that match public repository code.
- **How to Disable Data Sharing:**
  1. Open GitHub Settings.
  2. Navigate to Copilot settings.
  3. Disable the option allowing GitHub to use your data for AI model training.
  4. Optionally block suggestions matching public code.
- **Individual vs. Business Plans:** Individual users can manage training preferences, while Business and Enterprise plans provide organization-level controls and contractual data protections.

---

### 2. Cursor

#### Overview

- **Developer / Company:** Anysphere.
- **Main Purpose:** An AI-native code editor based on VS Code, designed around deep codebase context and multi-file editing.
- **How It Helps Developers:** Combines familiar VS Code workflows with predictive multi-line edits, codebase-aware chat, and integrated local and cloud agents.

#### Working Capabilities

- **Autocomplete (Supported):** Uses Cursor Tab to suggest multi-line completions and predict your next cursor edit location.
  - *Example:* Renaming a field in a TypeScript interface and accepting Cursor's suggested updates.

- **Chat (Supported):** Built-in chat sidebar where you can reference files, folders, or documentation using `@` mentions.
  - *Example:* Asking `@auth.js` why token refresh fails when a session cookie expires.

- **Agent (Supported):** Integrated Agent mode can search the repository, plan tasks, edit multiple files, run terminal commands and tests, and iterate on errors.
  - *Example:* Asking the agent to create a health endpoint, write unit tests, run `npm test`, and fix failures.

#### Student Pricing

- **Free Plan:** Free / Hobby ($0/month) includes limited chat and agent requests.
- **Student Discount:** The legacy one-year free Pro student offer has ended for new sign-ups.
- **Paid Subscription Prices:**
  - Plus: $8/month.
  - Premium: $30/month.
  - Super: $100/month.
  - Ultra: $200/month.
  - Teams: Varies by plan.
  - Enterprise: Custom pricing.
- **Student Eligibility:** No permanent global student verification discount is currently advertised.
- **Availability in India:** Students can use the free tier or available paid plans. A reported India-specific Cursor Start offer should be verified on the official pricing page before relying on its price.

#### Privacy and Security

- **Code and Prompt Data Handling:** With Privacy Mode enabled, Cursor applies additional protections to code and prompt data.
- **AI Model Training Policies:** Privacy Mode is designed to prevent code and prompts from being used for model training, subject to the applicable provider and retention policies.
- **Privacy Settings:** Privacy Mode toggle inside Cursor settings.
- **How to Disable Data Sharing:**
  1. Open Cursor Settings.
  2. Go to the General tab.
  3. Find Privacy Mode.
  4. Switch it ON.
- **Individual vs. Business Plans:** Teams and Enterprise plans offer centralized workspace privacy controls.

---

### 3. Claude Code

#### Overview

- **Developer / Company:** Anthropic.
- **Main Purpose:** An agentic coding assistant that operates in the terminal, IDE extensions, and web or desktop environments.
- **How It Helps Developers:** Focuses on understanding whole repositories, planning complex changes, editing files across a project, and running shell commands, tests, and Git workflows.

#### Working Capabilities

- **Autocomplete (Not Supported):** Claude Code does not provide traditional inline ghost-text autocomplete while typing.
- **Chat (Supported):** Interactive terminal sessions and IDE integrations support code explanations, file references, and debugging.
  - *Example:* Asking Claude Code to explain how authentication middleware works in `app/middleware.py`.

- **Agent (Supported):** Its main strength is agentic development. It can inspect files, plan changes, edit multiple files, execute tests, and fix errors.
  - *Example:* Asking Claude Code to migrate a JavaScript project's test suite from Jest to Vitest and fix broken imports.

#### Student Pricing

- **Free Plan:** Claude Free provides standard web and desktop chat but does not generally include Claude Code.
- **Student Discount:** No general individual student discount is advertised. Claude for Education is available through participating institutions.
- **Paid Subscription Prices:**
  - Claude Pro: $20/month.
  - Claude Max: Higher usage tiers starting at $100/month.
  - Claude Team: Paid per-seat plans.
  - Enterprise: Custom pricing.
  - API: Pay-as-you-go token pricing.
- **Student Eligibility:** Institutional access requires an eligible university partnership.
- **Availability in India:** Paid plans and API access are available in India. There is no general individual student discount.

#### Privacy and Security

- **Code and Prompt Data Handling:** Consumer accounts follow Anthropic's consumer privacy settings. Commercial and API usage follows applicable commercial data terms.
- **AI Model Training Policies:** Consumer users can manage model improvement preferences. Team, Enterprise, Education, and API data have different commercial protections.
- **Privacy Settings:** Account-level data privacy controls.
- **How to Disable Data Sharing:**
  1. Open [Claude Data Privacy Controls](https://claude.ai/settings/data-privacy-controls).
  2. Find the model improvement setting.
  3. Turn off "Help Improve our AI models".
- **Individual vs. Business Plans:** Business and institutional plans provide additional contractual data protections.

---

### 4. OpenAI Codex

#### Overview

- **Developer / Company:** OpenAI.
- **Main Purpose:** An AI software engineering agent available through the Codex CLI, IDE integrations, GitHub integrations, and ChatGPT.
- **How It Helps Developers:** Explores repositories, proposes code changes, runs tests locally or in isolated cloud environments, and helps automate multi-file bug fixes and pull requests.

#### Working Capabilities

- **Autocomplete (Not Supported Natively):** The official Codex IDE integration primarily works as an agentic assistant and inline-diff composer rather than a traditional tab-to-complete autocomplete tool.
- **Chat (Supported):** Interactive chat in the IDE, CLI, and ChatGPT interface to explain code, debug issues, and generate code patches.
  - *Example:* Asking Codex to rewrite a slow Python loop and preview the resulting code changes.

- **Agent (Supported):** Runs local or cloud-delegated tasks across multiple files, executes tests and shell commands, and can help prepare pull requests.
  - *Example:* Assigning Codex a bug report so it writes a reproduction test, edits source files, runs the test suite, and prepares a pull request.

#### Student Pricing

- **Free Plan:** ChatGPT Free provides limited Codex access where available.
- **Student Discount:** OpenAI's Codex for Students offer has eligibility restrictions and should be checked against its current official terms.
- **Paid Subscription Prices:**
  - ChatGPT Plus: $20/month.
  - ChatGPT Pro: Multiple paid tiers.
  - ChatGPT Business: Per-seat pricing.
  - Enterprise: Custom pricing.
  - API: Pay-as-you-go pricing.
- **Student Eligibility:** Student promotions may be restricted to selected countries and universities.
- **Availability in India:** No general India-specific Codex student subscription discount is advertised. Students can use eligible free access or standard paid plans.

#### Privacy and Security

- **Code and Prompt Data Handling:** Consumer ChatGPT accounts follow consumer data policies. API usage follows separate API data-handling terms.
- **AI Model Training Policies:** Consumer users can opt out of model improvement. Business, Enterprise, Edu, and API customer data are not used for training by default.
- **Privacy Settings:** Data Controls in ChatGPT.
- **How to Disable Data Sharing:**
  1. Open ChatGPT Settings.
  2. Navigate to Data Controls.
  3. Turn OFF "Improve the model for everyone".
- **Individual vs. Business Plans:** Consumer plans provide individual data controls, while Business and Enterprise plans have additional organizational protections.

---

### 5. Gemini Code Assist

#### Overview

- **Developer / Company:** Google (Google Cloud).
- **Main Purpose:** Google's AI coding assistant for IDEs and Google Cloud development workflows.
- **How It Helps Developers:** Provides inline completions, code explanations, unit test generation, and multi-file editing for supported deployments.

**Important 2026 Lifecycle Status:**

Google's Gemini Code Assist individual offering and commercial availability have undergone changes in 2026. The availability of consumer and business plans must be checked against current Google announcements and documentation before using this comparison.

#### Working Capabilities

The following describes the capabilities offered by Gemini Code Assist in supported deployments.

- **Autocomplete (Supported):** Generates inline code completions using surrounding file context.
  - *Example:* Writing a Flask route decorator and accepting an inline suggestion for the request handler.

- **Chat (Supported):** Provides an IDE side panel for answering questions, debugging, refactoring, and generating unit tests.
  - *Example:* Asking the chat panel to generate unit tests for a service class.

- **Agent (Supported):** Agent Mode can analyze project files, plan multi-step edits, and present changes for review.
  - *Example:* Asking Agent Mode to update an API version string across multiple backend files.

#### Student Pricing

- **Free Plan:** Availability of the individual offering must be checked against current Google announcements.
- **Student Discount:** No dedicated Gemini Code Assist student discount should be assumed without an official announcement.
- **Paid Subscription Prices:** Standard and Enterprise pricing depends on current Google Cloud offerings and contract status.
- **Student Eligibility:** Depends on the availability of the relevant Google offering.
- **Availability in India:** Check current Google Cloud availability and regional eligibility.

#### Privacy and Security

- **Code and Prompt Data Handling:** Google Cloud services use security controls such as encryption in transit and organizational access management.
- **AI Model Training Policies:** Google Cloud business offerings have separate data-use commitments from consumer Google products.
- **Privacy Settings:** Managed through Google Cloud organizational policies and IDE settings.
- **How to Disable Data Sharing:** Review the applicable Google Cloud terms and IDE telemetry settings.
- **Individual vs. Business Plans:** Consumer Google products and Google Cloud business offerings have different privacy terms.

---

## Comparison Table

| Feature | GitHub Copilot | Cursor | Claude Code | OpenAI Codex | Gemini Code Assist |
|---|---|---|---|---|---|
| Autocomplete | Yes | Yes | No | No native autocomplete | Yes |
| Chat | Yes | Yes | Yes | Yes | Yes |
| Agent | Yes | Yes | Yes | Yes | Yes |
| Student Pricing (India) | Free for verified students | Free tier; no general student discount | No general individual discount | No general India student discount | Check current availability |
| Privacy Controls | Training opt-out and public code filters | Privacy Mode | Model improvement controls | Data Controls | Google Cloud privacy controls |
| Main Advantage | GitHub integration | AI-native editor | Terminal-based coding agent | Local and cloud coding agent | Google Cloud integration |
| Best Use Case | Daily coding and GitHub workflows | Multi-file editing | Complex terminal workflows | Delegated coding tasks | Supported Google Cloud workflows |

---

## Official Documentation, Pricing, and Privacy Links

### GitHub Copilot

- **Documentation:** [GitHub Copilot Docs](https://docs.github.com/en/copilot)
- **Pricing:** [Copilot Plans](https://github.com/features/copilot/plans)
- **Privacy:** [GitHub Privacy Statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement)

### Cursor

- **Documentation:** [Cursor Docs](https://docs.cursor.com/)
- **Pricing:** [Cursor Pricing](https://www.cursor.com/pricing)
- **Students:** [Cursor Student Information](https://www.cursor.com/students)
- **Privacy:** [Cursor Privacy Policy](https://www.cursor.com/privacy)

### Claude Code

- **Documentation:** [Claude Code Docs](https://code.claude.com/docs/en/overview)
- **Pricing:** [Claude Pricing](https://claude.com/pricing)
- **Privacy:** [Anthropic Privacy Policy](https://www.anthropic.com/legal/privacy)

### OpenAI Codex

- **Documentation:** [OpenAI Codex Docs](https://developers.openai.com/codex/)
- **Pricing:** [ChatGPT Pricing](https://chatgpt.com/pricing)
- **API Pricing:** [OpenAI API Pricing](https://openai.com/api/pricing/)
- **Privacy:** [OpenAI Privacy Policy](https://openai.com/policies/privacy-policy)

### Gemini Code Assist

- **Documentation:** [Gemini Code Assist Docs](https://developers.google.com/gemini-code-assist/docs)
- **Pricing:** [Google Cloud Pricing](https://cloud.google.com/gemini/docs/codeassist/pricing)
- **Privacy:** [Google Privacy Policy](https://policies.google.com/privacy)
- **Google Cloud Privacy:** [Cloud Privacy Notice](https://cloud.google.com/terms/cloud-privacy-notice)

---

## Screenshot

**TODO:** Add a screenshot of the completed comparison table or rendered GitHub README.

Save the screenshot as:

`level-1/assets/ai-tools-comparison.png`

![AI Coding Tools Landscape Screenshot](./assets/ai-tools-comparison.png)

---

## What I Learned

*Review and personalize this reflection with your own observations before submitting.*

- **What I learned about AI coding tools:** Not all AI coding tools work the same way. Some are built directly into code editors for fast typing help, while others run in the terminal or cloud to handle larger multi-file tasks.

- **Differences between autocomplete, chat, and agent:** Autocomplete gives quick inline suggestions while typing. Chat lets developers ask questions, debug errors, and generate code. An agent goes further by planning steps, editing multiple files, running commands, and testing its results.

- **Which tools are useful for software development:** GitHub Copilot is a useful starting point for students because of its GitHub integration and student access. Cursor is useful for AI-assisted editing, while Claude Code and OpenAI Codex are helpful for repository-level development tasks.

- **Why AI-generated code must be understood and tested:** AI assistants can produce code that looks correct but contains logic bugs, outdated APIs, or security issues. Developers should read the code, understand how it works, and run tests before accepting it.

- **Why privacy matters when using AI tools:** Prompts and code snippets can contain confidential information. Developers should understand privacy settings and avoid sharing passwords, API keys, or private user information.

---

## Research Methodology

The information in this document was researched using official documentation, pricing pages, and privacy policies from the respective providers.

Pricing, student eligibility, product availability, and privacy policies can change over time. Readers should check the linked official sources for the latest information before making decisions.
