# AI Commit Message Drafts vs. Final Messages

Below is the comparison between raw AI-suggested commit messages and the edited conventional commit messages actually used on `feature/search-and-priority`.

| # | AI Draft Message | Final Message I Used | Reason for Edit |
| :--- | :--- | :--- | :--- |
| 1 | `"Updated cli.py to support priorities and sorting and improved overall task management"` | `feat: add --priority option to add and list commands` | AI claimed sorting was added (it was not) and omitted conventional `feat:` prefix; edited to match the exact diff. |
| 2 | `"Fixed bug in priorities where users could pass wrong strings and cleaned up code"` | `feat: validate priority values against low, medium, and high` | AI called a brand-new validation feature a "bug fix" and was vague about allowed values. |
| 3 | `"Added comprehensive full-text search engine with regex and filtering capabilities"` | `feat: add search subcommand for case-insensitive task matching` | AI exaggerated the implementation ("full-text search engine with regex"); actual code uses simple case-insensitive substring matching. |
| 4 | `"Added lots of tests for the entire todo application and verified everything works 100%"` | `test: add unit tests for priority validation and search command` | AI draft was over-broad and made an unverified "100%" claim; narrowed to the exact test file scope and `test:` type. |
| 5 | `"Updated documentation and README with complete installation guide and examples"` | `docs: update README with priority and search usage` | Shortened to clear imperative `docs:` format describing only what changed in `README.md`. |
