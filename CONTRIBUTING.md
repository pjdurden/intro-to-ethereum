# Contributing

Thanks for reading closely enough to want to improve this. A few notes so contributions land smoothly.

## What's welcome

- **Corrections** — factual errors, outdated numbers (APR, gas costs, constants), broken mental models. Open an issue or PR; cite a source where it helps.
- **Clarity** — a sentence that's confusing, a diagram that would help, a missing cross-link.
- **New diagrams** — animated SVGs are hand-authored and live in [`assets/`](assets/). Match the existing visual style (dark `#0d1117` background, monospace, restrained color: blue `#1f6feb` for neutral, green `#2ea043` for "verified/result", amber `#bb8009` for "provided/sibling", red `#f85149` for "burned/penalty").

## What to keep in mind

- **Bottom-up order is intentional.** Each chapter assumes the previous ones. If you add content, respect the dependency direction and add cross-links rather than re-explaining.
- **Accuracy over completeness.** This is an *intro*. Prefer a correct, motivated simplification to an exhaustive-but-overwhelming one. If you simplify, say so rather than stating something subtly false.
- **Scope is L1.** Rollups/L2 are a planned separate section — please don't fold L2 detail into the L1 chapters.

## Style

- Each chapter opens with a one-line framing quote, ends with a **Key takeaways** box and a link to the next chapter.
- Use **Mermaid** for flows/sequences (renders natively on GitHub) and **SVG** for anything that benefits from animation.
- Keep prose tight. A blockquote (`>`) is the place for the "why does this design exist" intuition.

## SVG notes

GitHub renders **SMIL** animation (`<animate>`, `<animateTransform>`) in SVGs embedded via `<img>` / markdown image syntax. Avoid `<script>` (stripped) and external font/image references (won't load). Test by viewing the raw file in a browser before submitting.
