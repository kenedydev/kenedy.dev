# Development

Instructions for anyone working on this repository, person or AI agent.

## Before starting

- How the site is built and served: [architecture.md](architecture.md).
- What is in `docs/` is decided. A change that makes or revises a decision updates the document in the same pull request as the code.

## Privacy

The repository is public, and so is its history. Nothing personal goes into code, documentation, commits, branches or pull requests, beyond what the owner chose to publish on the page. Review the diff with that in mind before each commit.

## Code

- Simple and direct. An abstraction only when it has a second real use.
- Prefer what the browser already does: semantic HTML first, then CSS, and JavaScript only for what those two cannot do.
- Do not split a function only to make it short. One linear, readable function is better than several that are called once.
- Remove what is no longer used in the same change that stops using it.
- CSS classes follow [BEM](https://en.bem.info/methodology/quick-start/). Rules stay flat; nesting is only for states, pseudo-elements and a media query that changes that block alone. A media query that changes the whole page appears once, at the end of the file.
- Identifiers, file names, documentation and commits in English.

## File and directory names

- Lowercase, without accents. `_` separates words and `__` separates parts, from the general to the specific: `font__jetbrains_mono.woff2`.
- The name says what the file is without depending on its directory. Few directories, as flat as possible.
- No name starts with `_`: GitHub Pages does not publish it.
- Exceptions: names required by tools, such as `README.md` and `_config.yml`.

## Comments

Only for what the code cannot say: the reason for a choice that is not obvious, or an external constraint. Short. Never describe what the code does or what changed.

## Accessibility

- Semantic HTML, with one `h1` and headings in order.
- Text contrast of at least 4.5:1.
- Touch targets of at least 44 px.
- What is decorative is hidden from screen readers.
- With `prefers-reduced-motion`, the page opens ready and still.
- At most three flashes per second, in any part of the page.

## Checking a change

There is no test suite. Before opening the pull request, check in the browser what the change affects:

- Chromium and Firefox, with no errors in the console;
- widths from 320 px to 3440 px, with no horizontal scrolling;
- keyboard only, with visible focus;
- `prefers-reduced-motion` on, and JavaScript off.

## Commits

[Conventional Commits](https://www.conventionalcommits.org), in English.

- Subject: `type(scope): summary`, in the imperative. The scope is optional and names the part of the page or project: `intro`, `grid`, `terminal`, `docs`.
- Types: `feat`, `fix`, `refactor`, `perf`, `docs`, `chore`.
- Body: the reason, when the diff does not show it. In a `fix`, the symptom and the cause.
- One logical change per commit.

## Branches and pull requests

- One branch per pull request, created from an up-to-date `main` and deleted after the merge: `type/short-description`, as in `feat/intro-text`.
- The title follows the format of the commit subject.
- The body has short sections: **Why**, **What**, **Testing** and, when something was left out on purpose, **Follow-ups**.
- Merging into `main` publishes the site, so every pull request leaves the page consistent: nothing broken or half done, and no link or command that leads nowhere.
- Merge with a merge commit, never squash: the commits are the history.

## Documentation

- Only what changes what gets built or decided. No status, no version numbers.
- Each piece of information in one place; the other documents link to it.
- A discarded alternative that someone would propose again stays next to the decision, with the reason.
