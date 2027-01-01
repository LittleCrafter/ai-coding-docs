# Source: OpenCode

- **Owner:** OpenCode / anomalyco
- **Canonical source:** https://github.com/anomalyco/opencode (`services/site/src/docs/content/`)
- **Official docs site:** https://opencode.ai/docs/
- **License:** MIT License — see [`./LICENSE`](./LICENSE) (copied verbatim from
  the upstream repository).
- **How mirrored:** MDX files downloaded from the `anomalyco/opencode`
  repository via `raw.githubusercontent.com` and converted to standard
  Markdown: the YAML frontmatter block is stripped and its title re-emitted as
  the page's heading, imports are removed, `<Callout>` blocks become GitHub
  Alerts, `<CodeTabs>` become labeled fenced code blocks, `<Card>` items
  become bullet links, `<img src={`${import.meta.env.BASE_URL}assets/...`} />`
  tags become standard Markdown images, JSX wrappers are removed while
  preserving inner text, the content a `<Tabs>` container indented is
  re-indented to the column that container sat at, cross-references written as
  docs-root-relative `/...`, `/docs/...`, or full `https://opencode.ai/docs/...`
  URLs are rewritten to local links, and references to the repository's static
  assets (under `services/site/public/docs/assets/`) are rewritten to the
  copies stored alongside this content (under `./assets/`).

Content © the OpenCode authors. Licensed under the MIT License; the license is
included alongside this content as required by its terms.
