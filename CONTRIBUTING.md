# Contributing

Thanks for helping improve the playbook.

## What helps most

- **Corrections:** a wrong figure, a broken link or an unclear passage.
- **Better evidence:** newer or more independent sources, especially ones that contradict the playbook.
- **Field experience:** what happened when a team tried a gate, tier or metric. Remove anything confidential first.

For a small fix, open a pull request. For a new section or a change to the operating model, open an issue first.

## Making a change

1. Edit the source in `src/`, not the PDF or PPTX directly.
2. Run `npm run build`. The PDF step prints how full each page is and lists any overflow.
3. Look at the pages and slides you changed.
4. If a fact appears in both the PDF and the deck, update both. Update the README if it appears there too.
5. Commit the rebuilt PDF and PPTX with your source change. The GIF is exported from the deck by hand, so say in the pull request if your change makes it out of date.

## Standards for content

- Link every figure to its source, and say who was measured and what was compared.
- Say when a source sells something related to its finding.
- Label models, estimates and invented examples as such.
- Keep recommendations separate from research findings.
- Use plain language, and define a term the first time it appears.
