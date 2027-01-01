"""Source: Xiaomi MiMo API.

Xiaomi MiMo publishes its API Open Platform documentation at
``https://mimo.mi.com/docs/`` and exposes an official ``llms.txt`` index at
``https://mimo.mi.com/llms.txt`` listing English ``.md`` twins under
``/docs/en-US/``.

This adapter mirrors the technical documentation only, excluding ``news/``,
``quick-start/promotions/``, and ``quick-start/terms/``. The upstream ``.md``
twins include custom MDX components (``<ProcessNode>``, ``<Container>``,
``<TabItem>``, ``<CollapseItem>``, ``<Segmented>``, ``<InlineSchemaV2>``,
``<UrlBase>``, ``<ToolGrid>``) and verbose inline HTML wrappers (``<span>``,
``<colgroup>``, ``<div>``), so the optional ``fetch_markdown`` hook normalizes
each page into clean standard Markdown before hashing.
"""

from __future__ import annotations

import json
import posixpath
import re
from typing import TYPE_CHECKING, Any
from urllib.parse import unquote, urlparse

from ..core import fetch
from ..core.fenced_code import (
    MAX_FENCE_INDENT,
    iter_indented_fence_spans,
    protect_fenced_code,
    restore_fenced_code,
)
from ..core.page import Page
from .base import (
    SourceConfig,
    ensure_discovered_pages,
    ensure_known_slugs,
    try_make_page,
    warn_duplicate_slug,
)

if TYPE_CHECKING:
    import httpx

SITE_URL = "https://mimo.mi.com"
LLMS_TXT_URL = f"{SITE_URL}/llms.txt"
DOCS_PREFIX = "/docs/en-US/"
EXCLUDED_PREFIXES = (
    "news/",
    "quick-start/promotions/",
    "quick-start/terms/",
)

CONFIG = SourceConfig(
    name="mimo-api",
    title="Xiaomi MiMo API",
    home_url=f"{SITE_URL}/docs/welcome",
    generate_whats_new=False,
    version="—",
    origin="mimo.mi.com (`docs/en-US/`)",
    how_mirrored="scraping (`llms.txt` → `.md` twins → Markdown normalization)",
)

_LLMS_LINK_RE = re.compile(
    r"\[[^\]]+\]\((https://mimo\.mi\.com/docs/en-US/[^\s)]+\.md)\)"
)
_HEADING_TAG_SUFFIX_RE = re.compile(r"\s*【h([1-6])】\s*$")
_COLGROUP_RE = re.compile(
    r"<colgroup\b[^>]*>.*?</colgroup\s*>", re.DOTALL | re.IGNORECASE
)
_SPAN_TAG_RE = re.compile(r"</?span\b[^>]*>", re.IGNORECASE)
_DIV_TAG_RE = re.compile(r"</?div\b[^>]*>", re.IGNORECASE)
_IMG_TAG_RE = re.compile(r"<img\b([^>]*)/?>", re.DOTALL | re.IGNORECASE)
_IMG_SRC_RE = re.compile(r"""src\s*=\s*["']([^"']+)["']""", re.IGNORECASE)
_IMG_ALT_RE = re.compile(r"""alt\s*=\s*["']([^"']*)["']""", re.IGNORECASE)

_WRAPPER_TAGS_RE = re.compile(
    r"</?(?:Process|ProcessNode|Container|Collapse|CollapseItem|Tab|TabItem|Segmented|Segment)\b(?:\s[^>]*)?>",
    re.DOTALL,
)
_INLINE_SCHEMA_RE = re.compile(
    r"<InlineSchemaV2\b[^>]*\bschema=\{`(.*?)`\}[^>]*?(?:/>|>\s*</InlineSchemaV2\s*>)",
    re.DOTALL,
)
_URL_BASE_RE = re.compile(
    r"<UrlBase\b[^>]*\bcontent=\{JSON\.stringify\((.*?)\)\}[^>]*?(?:/>|>\s*</UrlBase\s*>)",
    re.DOTALL,
)
_TOOL_GRID_RE = re.compile(
    r"<ToolGrid\b[^>]*\bcontent=\{JSON\.stringify\((.*?)\)\}[^>]*?(?:/>|>\s*</ToolGrid\s*>)",
    re.DOTALL,
)
_PROCESS_NODE_OPEN_RE = re.compile(
    r"<ProcessNode\b[^>]*\btitle=\{`(.*?)`\}[^>]*>", re.DOTALL
)
_CONTAINER_BLOCK_RE = re.compile(
    r"<Container\b[^>]*\bbuttons=\{`(.*?)`\}[^>]*>(.*?)</Container\s*>", re.DOTALL
)
_COLLAPSE_ITEM_OPEN_RE = re.compile(
    r"<CollapseItem\b[^>]*\btitle=\{`(.*?)`\}[^>]*>", re.DOTALL
)
_TAB_ITEM_OPEN_RE = re.compile(r"<TabItem\b[^>]*\blabel=\{`(.*?)`\}[^>]*>", re.DOTALL)
_SEGMENTED_BLOCK_RE = re.compile(
    r"<Segmented\b[^>]*\bconfigs=\{`(.*?)`\}[^>]*>(.*?)</Segmented\s*>", re.DOTALL
)
_SEGMENT_OPEN_RE = re.compile(r"<Segment\b[^>]*\bkeys=\{`(.*?)`\}[^>]*>", re.DOTALL)

_DOCS_LINK_RE = re.compile(
    r"\]\(((?:https://mimo\.mi\.com)?/docs/([^)\s#?]+)(?:\.md)?([#?][^)\s]*)?)\)"
)

_KNOWN_SLUGS: set[str] = set()
_SLUG_BY_ROUTE: dict[str, str] = {}


def _slug_from_rel(rel: str) -> str:
    """Turn a URL-encoded docs-relative ``.md`` path into a safe mirror slug."""
    decoded = unquote(rel)
    if decoded.endswith(".md"):
        decoded = decoded[:-3]
    parts: list[str] = []
    for raw_part in decoded.split("/"):
        part = raw_part.strip().lower()
        part = part.replace("&", "-and-")
        part = re.sub(r"\s+", "-", part)
        part = re.sub(r"[^a-z0-9._-]+", "-", part)
        part = re.sub(r"-{2,}", "-", part).strip("-")
        if part:
            parts.append(part)
    return "/".join(parts)


def discover(client: httpx.Client) -> list[Page]:
    """Discover Xiaomi MiMo technical documentation pages from ``llms.txt``."""
    llms_text = fetch.get_with_retry(client, LLMS_TXT_URL)
    pages: list[Page] = []
    seen_slugs: set[str] = set()
    route_map: dict[str, str] = {}

    for match in _LLMS_LINK_RE.finditer(llms_text):
        md_url = match.group(1).strip()
        parsed = urlparse(md_url)
        if not parsed.path.startswith(DOCS_PREFIX):
            continue
        rel = parsed.path[len(DOCS_PREFIX) :]
        if rel.startswith(EXCLUDED_PREFIXES):
            continue

        slug = _slug_from_rel(rel)
        if not slug:
            continue
        if slug in seen_slugs:
            warn_duplicate_slug(slug, md_url)
            continue
        seen_slugs.add(slug)

        decoded_route = unquote(rel)
        if decoded_route.endswith(".md"):
            decoded_route = decoded_route[:-3]
        route_map[decoded_route] = slug
        route_map[decoded_route.lower()] = slug
        route_map[slug] = slug

        group = slug.split("/", 1)[0] if "/" in slug else "root"
        source_url = md_url[:-3] if md_url.endswith(".md") else md_url
        page = try_make_page(
            md_url,
            slug=slug,
            source_url=source_url,
            source_md_url=md_url,
            source_id=rel,
            group=group,
        )
        if page is not None:
            pages.append(page)

    pages.sort(key=lambda p: p.slug)
    ensure_discovered_pages(pages, "mimo-api", f"llms.txt {LLMS_TXT_URL!r}")

    _KNOWN_SLUGS.clear()
    _KNOWN_SLUGS.update(p.slug for p in pages)
    _SLUG_BY_ROUTE.clear()
    _SLUG_BY_ROUTE.update(route_map)
    return pages


def _format_schema_nodes(nodes: list[Any], depth: int = 0) -> list[str]:
    """Render ``InlineSchemaV2`` JSON schema entries as nested Markdown bullets."""
    lines: list[str] = []
    indent = "  " * depth
    for node in nodes:
        if not isinstance(node, dict):
            continue
        name = str(node.get("name", "")).strip()
        node_type = str(node.get("type", "")).strip()
        required = bool(node.get("required"))
        desc = " ".join(str(node.get("description", "")).splitlines()).strip()

        meta_parts = [
            p
            for p in (
                f"`{node_type}`" if node_type else "",
                "required" if required else "",
            )
            if p
        ]
        meta = f" ({', '.join(meta_parts)})" if meta_parts else ""
        head = f"**{name}**{meta}" if name else meta.strip()
        if head and desc:
            lines.append(f"{indent}- {head} — {desc}")
        elif head:
            lines.append(f"{indent}- {head}")
        elif desc:
            lines.append(f"{indent}- {desc}")

        children = node.get("children")
        if isinstance(children, list) and children:
            lines.extend(_format_schema_nodes(children, depth + 1))
    return lines


def _convert_inline_schemas(text: str) -> str:
    """Convert ``<InlineSchemaV2 schema={`[...]`}>`` blocks into bullet lists."""

    def _replace(match: re.Match[str]) -> str:
        raw = match.group(1).strip()
        try:
            data = json.loads(raw)
        except json.JSONDecodeError:
            return ""
        if not isinstance(data, list):
            return ""
        rendered = _format_schema_nodes(data)
        return "\n".join(rendered) if rendered else ""

    return _INLINE_SCHEMA_RE.sub(_replace, text)


def _convert_url_base(text: str) -> str:
    """Convert ``<UrlBase content={JSON.stringify(...)} />`` cards to Markdown."""

    def _replace(match: re.Match[str]) -> str:
        try:
            data = json.loads(match.group(1).strip())
        except json.JSONDecodeError:
            return ""
        cards = data.get("cards") if isinstance(data, dict) else None
        if not isinstance(cards, list):
            return ""
        blocks: list[str] = []
        for card in cards:
            if not isinstance(card, dict):
                continue
            parts: list[str] = []
            title = str(card.get("title", "")).strip()
            desc = str(card.get("description", "")).strip()
            if title:
                parts.append(f"#### {title}")
            if desc:
                parts.append(desc)
            bullets: list[str] = []
            for field in card.get("fields", []) or []:
                if isinstance(field, dict):
                    label = str(field.get("label", "")).strip()
                    url = str(field.get("url", "")).strip()
                    if url:
                        bullets.append(f"- {label} `{url}`" if label else f"- `{url}`")
            for key_info in card.get("keys", []) or []:
                if isinstance(key_info, dict):
                    label = str(key_info.get("label", "")).strip()
                    value = str(key_info.get("value", "")).strip()
                    if value:
                        bullets.append(
                            f"- {label} `{value}`" if label else f"- `{value}`"
                        )
            if bullets:
                parts.append("\n".join(bullets))
            if parts:
                blocks.append("\n\n".join(parts))
        return "\n\n".join(blocks)

    return _URL_BASE_RE.sub(_replace, text)


def _convert_tool_grid(text: str) -> str:
    """Convert ``<ToolGrid content={JSON.stringify(...)} />`` items to bullet links."""

    def _replace(match: re.Match[str]) -> str:
        try:
            data = json.loads(match.group(1).strip())
        except json.JSONDecodeError:
            return ""
        items = data.get("items") if isinstance(data, dict) else None
        if not isinstance(items, list):
            return ""
        lines: list[str] = []
        for item in items:
            if not isinstance(item, dict):
                continue
            name = str(item.get("name", "")).strip()
            desc = " ".join(str(item.get("description", "")).splitlines()).strip()
            href = str(item.get("href", "")).strip()
            if href.startswith("/"):
                href = f"{SITE_URL}{href}"
            if name and href:
                head = f"**[{name}]({href})**"
            elif name:
                head = f"**{name}**"
            else:
                continue
            lines.append(f"- {head} — {desc}" if desc else f"- {head}")
        return "\n".join(lines)

    return _TOOL_GRID_RE.sub(_replace, text)


def _convert_process_nodes(text: str) -> str:
    """Convert ``<ProcessNode title={`... 【hN】`}>`` tags into Markdown headings."""

    def _replace(match: re.Match[str]) -> str:
        title = match.group(1).strip()
        level = 3
        suffix = _HEADING_TAG_SUFFIX_RE.search(title)
        if suffix:
            level = int(suffix.group(1))
            title = title[: suffix.start()].strip()
        return f"\n\n{'#' * level} {title}\n\n" if title else "\n\n"

    return _PROCESS_NODE_OPEN_RE.sub(_replace, text)


def _convert_containers(text: str) -> str:
    """Convert ``<Container buttons={`[...]`}>`` blocks into prose plus links."""

    def _replace(match: re.Match[str]) -> str:
        body = match.group(2).strip()
        links: list[str] = []
        try:
            buttons = json.loads(match.group(1).strip())
        except json.JSONDecodeError:
            buttons = []
        if isinstance(buttons, list):
            for btn in buttons:
                if not isinstance(btn, dict):
                    continue
                label = str(btn.get("text", "")).strip()
                url = str(btn.get("url", "")).strip()
                if label and url:
                    links.append(f"- [{label}]({url})")
        parts = [p for p in (body, "\n".join(links)) if p]
        return "\n\n".join(parts)

    return _CONTAINER_BLOCK_RE.sub(_replace, text)


def _convert_segmented(text: str) -> str:
    """Convert ``<Segmented>`` / ``<Segment>`` blocks into bold option labels."""

    def _replace(match: re.Match[str]) -> str:
        labels: dict[str, str] = {}
        try:
            configs = json.loads(match.group(1).strip())
        except json.JSONDecodeError:
            configs = []
        if isinstance(configs, list):
            for cfg in configs:
                if not isinstance(cfg, dict):
                    continue
                for opt in cfg.get("options", []) or []:
                    if isinstance(opt, dict):
                        key = str(opt.get("key", "")).strip()
                        label = str(opt.get("label", "")).strip()
                        if key and label:
                            labels[key] = label

        def _seg_repl(seg_match: re.Match[str]) -> str:
            try:
                keys = json.loads(seg_match.group(1).strip())
            except json.JSONDecodeError:
                keys = []
            resolved = [labels.get(str(k), str(k)) for k in keys if str(k).strip()]
            return f"\n\n**{' / '.join(resolved)}**\n\n" if resolved else "\n\n"

        return _SEGMENT_OPEN_RE.sub(_seg_repl, match.group(2))

    return _SEGMENTED_BLOCK_RE.sub(_replace, text)


def _convert_images(text: str) -> str:
    """Convert HTML ``<img src="..." alt="..." />`` tags to Markdown images."""

    def _replace(match: re.Match[str]) -> str:
        attrs = match.group(1)
        src_match = _IMG_SRC_RE.search(attrs)
        if not src_match:
            return ""
        src = src_match.group(1).strip()
        alt_match = _IMG_ALT_RE.search(attrs)
        alt = alt_match.group(1).strip() if alt_match else ""
        if alt == "图片":
            alt = ""
        return f"![{alt}]({src})"

    return _IMG_TAG_RE.sub(_replace, text)


def _rewrite_internal_links(
    text: str, current_slug: str, route_map: dict[str, str]
) -> str:
    """Rewrite mirrored MiMo ``/docs/en-US/...`` links to relative ``.md`` paths."""
    current_dir = posixpath.dirname(current_slug) or "."

    def _replace(match: re.Match[str]) -> str:
        raw_route = match.group(2)
        suffix = match.group(3) or ""
        if not raw_route.startswith("en-US/"):
            return match.group(0)
        rel = unquote(raw_route[len("en-US/") :])
        if rel.endswith(".md"):
            rel = rel[:-3]
        target_slug = (
            route_map.get(rel)
            or route_map.get(rel.lower())
            or route_map.get(_slug_from_rel(rel))
        )
        if not target_slug:
            return match.group(0)
        relative = posixpath.relpath(f"{target_slug}.md", current_dir)
        if not relative.startswith((".", "/")):
            relative = f"./{relative}"
        return f"]({relative}{suffix})"

    return _DOCS_LINK_RE.sub(_replace, text)


def _fence_placeholder(index: int) -> str:
    """Return an opaque HTML-comment token representing shielded code block *index*."""
    return f"<!-- MIMO_CODE_BLOCK_{index} -->"


def _iter_fence_spans(text: str):
    """Yield ``(start, end)`` spans of fenced code blocks indented up to CommonMark limit."""
    return iter_indented_fence_spans(text, max_indent=MAX_FENCE_INDENT)


def _normalize_page(
    content: str,
    slug: str,
    *,
    route_map: dict[str, str] | None = None,
) -> str:
    """Convert one MiMo upstream ``.md`` twin into clean standard Markdown."""
    if route_map is None:
        route_map = _SLUG_BY_ROUTE

    text, blocks = protect_fenced_code(
        content.lstrip("\ufeff"),
        spans=_iter_fence_spans,
        placeholder=_fence_placeholder,
    )
    text = _convert_inline_schemas(text)
    text = _convert_url_base(text)
    text = _convert_tool_grid(text)
    text = _convert_process_nodes(text)
    text = _convert_containers(text)
    text = _COLLAPSE_ITEM_OPEN_RE.sub(
        lambda m: f"\n\n**{m.group(1).strip()}**\n\n", text
    )
    text = _TAB_ITEM_OPEN_RE.sub(lambda m: f"\n\n**{m.group(1).strip()}**\n\n", text)
    text = _convert_segmented(text)
    text = _WRAPPER_TAGS_RE.sub("", text)
    text = _COLGROUP_RE.sub("", text)
    text = _SPAN_TAG_RE.sub("", text)
    text = _DIV_TAG_RE.sub("", text)
    text = _convert_images(text)
    text = _rewrite_internal_links(text, slug, route_map)
    text = re.sub(r"^[ \t]+$", "", text, flags=re.MULTILINE)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return restore_fenced_code(text, blocks, _fence_placeholder).strip() + "\n"


def fetch_markdown(client: httpx.Client, page: Page) -> tuple[str, str]:
    """Pipeline hook: fetch one MiMo ``.md`` twin and return ``(markdown, hash)``."""
    ensure_known_slugs("mimo-api", _KNOWN_SLUGS, page.slug)
    raw = fetch.get_with_retry(client, page.source_md_url)
    try:
        markdown = _normalize_page(raw, page.slug)
    except Exception as exc:
        raise fetch.FetchError(
            f"Markdown normalisation failed for {page.slug}: {exc}"
        ) from exc
    if not fetch.validate_markdown(markdown):
        raise fetch.FetchError(f"validation failed for {page.slug} (not Markdown?)")
    return markdown, fetch.content_hash(markdown)
