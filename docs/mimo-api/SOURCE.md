# Source: Xiaomi MiMo API

- **Owner:** Xiaomi
- **Canonical source:** https://mimo.mi.com/docs/welcome (`llms.txt` → `/docs/en-US/*.md`)
- **License:** Public documentation; no explicit redistribution license.
- **How mirrored:** technical pages discovered via `https://mimo.mi.com/llms.txt`
  (excluding `news/`, `quick-start/promotions/`, and `quick-start/terms/`). Each
  English `.md` twin is normalized to standard Markdown: custom MDX components
  (`<ProcessNode>`, `<Container>`, `<TabItem>`, `<CollapseItem>`, `<Segmented>`,
  `<InlineSchemaV2>`, `<UrlBase>`, `<ToolGrid>`) are converted to headings,
  lists, labels, and links; presentation wrappers (`<span>`, `<div>`,
  `<colgroup>`) are removed; HTML `<img>` tags become Markdown images pointing
  at the upstream CDN; and internal `/docs/en-US/` cross-links are rewritten to
  local relative paths.

Content © Xiaomi. Redistributed here for offline reference and change-tracking
only; all rights remain with Xiaomi. Trademarks belong to their respective
owners.
