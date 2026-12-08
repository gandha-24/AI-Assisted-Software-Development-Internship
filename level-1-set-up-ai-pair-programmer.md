# Level 1 – Set Up an AI Pair Programmer

This task documents setting up GitHub Copilot in Visual Studio Code, testing AI coding assistance with Copilot Fusion – Standard, reviewing privacy settings, and controlling inline code suggestions.

- **Task:** Level 1 – Set Up an AI Pair Programmer
- **Tool:** GitHub Copilot – Fusion Standard
- **Definition of Done:** Set up GitHub Copilot in VS Code, use Copilot Fusion Standard to test AI coding assistance, review privacy settings, and learn how to enable and disable inline suggestions.

---

## 1. Overview

For this task, I set up **GitHub Copilot** in **Visual Studio Code** to work as an AI pair programmer. I selected **Copilot Fusion – Standard** from the model selector in Copilot Chat to get assistance with generating and understanding code.

---

## 2. Installation and Setup

I completed the setup using the following steps:

1. Opened **Visual Studio Code**.
2. Opened the **Extensions** view using `Ctrl + Shift + X`.
3. Searched for **GitHub Copilot**.
4. Installed and enabled the official **GitHub Copilot** extension.
5. Signed in using my GitHub account.
6. Opened **GitHub Copilot Chat**.
7. Selected **Copilot Fusion – Standard** from the model selector.

---

## 3. Testing GitHub Copilot

To test Copilot's assistance, I created a simple HTML file ([`index.html`](./index.html)) and asked Copilot to generate a heading, paragraph, and button. I reviewed the suggested HTML code, saved the file, and opened it in my web browser to verify that the page rendered and the button worked as expected.

### Screenshots

> **TODO:** Add your screenshots to the `assets/` folder and update the filenames below if needed.

![Copilot HTML Code Generation in VS Code](./assets/copilot-test-code.png)

![HTML Page Tested in Browser](./assets/copilot-browser-output.png)

---

## 4. Privacy Settings

I reviewed the GitHub Copilot and VS Code privacy settings to understand how code and prompts are handled:

- **AI Model Training:** Checked whether GitHub is allowed to use my Copilot interactions (prompts and code context) for AI model training.
- **Public Code Matching:** Checked whether suggestions matching publicly available code are allowed or blocked.
- **VS Code Telemetry vs. Copilot Data Settings:** Learned the difference between general **VS Code telemetry** (editor diagnostics and usage metrics) and **GitHub Copilot data settings** (how prompts, code snippets, training preferences, and public code filters are handled).
- **Safe Usage Practices:** Reinforced that passwords, API keys, personal information, and confidential project data must never be shared with AI tools.

### Screenshot

> **TODO:** Add a screenshot of your Copilot privacy settings page.

![GitHub Copilot Privacy Settings](./assets/copilot-privacy-settings.png)

---

## 5. Enabling and Disabling Suggestions

I learned how to control inline code suggestions using both the **Copilot status bar menu** and **VS Code settings**:

- **VS Code Setting (`github.copilot.enable`):**
  - `true` — enables inline suggestions.
  - `false` — disables inline suggestions.
- **Temporary Pause:** Learned how to temporarily pause inline suggestions using the **Snooze** option from the Copilot status bar menu without permanently changing the setting.

### Screenshot

> **TODO:** Add a screenshot showing the Copilot status bar menu or `github.copilot.enable` setting in VS Code.

![Enabling and Disabling Copilot Suggestions](./assets/copilot-toggle-suggestions.png)

---

## 6. What I Learned

- How to install and configure GitHub Copilot in Visual Studio Code.
- How to select and use **Copilot Fusion – Standard** for coding assistance.
- How AI can help both generate and explain code step by step.
- How to review privacy, model training, and data-sharing settings.
- How to enable, disable, and temporarily snooze inline suggestions.
- Why AI-generated code must always be carefully reviewed and tested before use.

---

## 7. AI Usage Disclosure

I used **GitHub Copilot (Copilot Fusion – Standard)** to assist with generating and understanding the HTML code for this task. I reviewed all suggestions and tested the output in the browser before using it.

---

## 8. Official Learning Resources

- [Set up GitHub Copilot in VS Code](https://code.visualstudio.com/docs/setup/copilot)
- [Configure GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/set-up-copilot/configure-in-ide)
- [GitHub Copilot privacy and account settings](https://docs.github.com/en/copilot/how-tos/manage-your-account/manage-policies)
- [Getting code suggestions](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/copilot-for-common-tasks/get-ide-code-suggestions)
