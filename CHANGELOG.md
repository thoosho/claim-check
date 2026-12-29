# Changelog

## 0.2.0

Now it also shows who reviewed a change, and what nobody looked at. Nothing you use from 0.1.0 has to change.

**How well does it work?** On 30 real bugs from public Python projects it noticed 12. In 15 of the 30 it still flagged
something after the fix. It is an early experiment, and a pass is not proof.

**New**

- **Review notes:** one line that says which AI model family, or which person, reviewed which files.
  `claim-check reviews` shows the gaps: too few kinds of reviewers, files nobody saw, and risky files that want more eyes.
  `claim-check note` writes a line for you. No AI decides anything here. [How it works](docs/review-notes.md)
- **On every pull request:** the GitHub action can show those gaps in the summary and in one comment (`reviews: "true"`).
  `claim-check reviews --each` lists every change on a branch, and makes a badge.
- **A new check for sign-up,** `signin/taken-name-kept`: signing up with a name that is taken must not give away the account.

**Fixed**

- `claim-check run` no longer stops with a crash when a failing input has letters that the terminal can't show. Found in
  [issue 18](https://github.com/yaitsmesj/claim-check/issues/18), fixed by
  [@jeremyjpj0916](https://github.com/jeremyjpj0916). `claim-check reviews` and `note` do the same.
- `claim-check reviews` gives one clear line when it runs outside a git repository or doesn't know a branch.

## 0.1.0

First version: 47 intents in six packs (`core`, `cache`, `payments`, `failures`, `signin`, `uploads`), the gate, claims files, reports, and
adapters for Python, commands, sessions in any language and websites. A GitHub action, a skill for coding assistants, and a
small shop with 29 mistakes to plant.
