"""Tests for the Xiaomi MiMo API source adapter (mirror.sources.mimo_api)."""

from conftest import _FakeClient, _Resp
from mirror.sources import mimo_api


def test_discover_filters_non_technical_sections_and_normalizes_slugs():
    """discover() excludes news/promotions/terms and sanitizes URL-encoded paths."""
    llms = "\n".join(
        [
            "- [First API Call](https://mimo.mi.com/docs/en-US/quick-start/summary/first-api-call.md)",
            "- [Plans and Pricing](https://mimo.mi.com/docs/en-US/quick-start/faq/token-plan/Plans%26Pricing.md)",
            "- [Subscription](https://mimo.mi.com/docs/en-US/tokenplan/Token%20Plan/subscription.md)",
            "- [Claude Code](https://mimo.mi.com/docs/en-US/integration/claudecode.md)",
            "- [Promo](https://mimo.mi.com/docs/en-US/quick-start/promotions/refer.md)",
            "- [Terms](https://mimo.mi.com/docs/en-US/quick-start/terms/user-agreement.md)",
            "- [News](https://mimo.mi.com/docs/en-US/news/latest/v2-6.md)",
        ]
    )
    pages = mimo_api.discover(_FakeClient([_Resp(200, llms)]))
    slugs = [p.slug for p in pages]
    assert slugs == [
        "integration/claudecode",
        "quick-start/faq/token-plan/plans-and-pricing",
        "quick-start/summary/first-api-call",
        "tokenplan/token-plan/subscription",
    ]
    by_slug = {p.slug: p for p in pages}
    assert (
        by_slug["quick-start/faq/token-plan/plans-and-pricing"].source_url
        == "https://mimo.mi.com/docs/en-US/quick-start/faq/token-plan/Plans%26Pricing"
    )
    assert by_slug["integration/claudecode"].group == "integration"


def test_normalize_page_converts_mimo_mdx_and_html():
    """Custom MiMo MDX tags, HTML wrappers, and images normalize cleanly."""
    raw = """# First API Call

<Process>
<ProcessNode title={`Log in 【h3】`}>

<Container buttons={`[{"text":"Register","url":"https://id.mi.com/"}]`}>
Visit the console.
</Container>

</ProcessNode>
</Process>

<UrlBase content={JSON.stringify({"cards":[{"title":"Pay-as-you-go","description":"Usage based.","fields":[{"label":"Anthropic API:","url":"https://api.xiaomimimo.com/anthropic"}]}]})} />

<ToolGrid content={JSON.stringify({"items":[{"name":"MiMo Code","description":"Coding assistant","href":"/docs/tokenplan/integration/mimo-code"}]})} />

<Segmented configs={`[{"key":"A","options":[{"key":"A1","label":"English"}]}]`}>
<Segment keys={`["A1"]`}>
Hello <span style="color:red">world</span>.
</Segment>
</Segmented>

<Tab>
<TabItem label={`Python SDK`}>
```python
print("<TabItem> stays untouched inside code")
```
</TabItem>
</Tab>

<InlineSchemaV2 schema={`[{"name":"messages","type":"array","required":true,"description":"Message list.","children":[{"name":"role","type":"string","description":"Message role."}]}]`} />

<img src="https://aistudio-cdn.xiaomimimo.com/example.png" alt="图片" />
"""
    md = mimo_api._normalize_page(
        raw, "quick-start/summary/first-api-call", route_map={}
    )
    assert "### Log in" in md
    assert "【h3】" not in md
    assert "- [Register](https://id.mi.com/)" in md
    assert "#### Pay-as-you-go" in md
    assert "`https://api.xiaomimimo.com/anthropic`" in md
    assert (
        "- **[MiMo Code](https://mimo.mi.com/docs/tokenplan/integration/mimo-code)** — Coding assistant"
        in md
    )
    assert "**English**" in md
    assert "Hello world." in md
    assert "**Python SDK**" in md
    assert 'print("<TabItem> stays untouched inside code")' in md
    assert "- **messages** (`array`, required) — Message list." in md
    assert "  - **role** (`string`) — Message role." in md
    assert "![](https://aistudio-cdn.xiaomimimo.com/example.png)" in md
    assert "<Process" not in md
    assert "<span" not in md


def test_normalize_page_rewrites_internal_en_us_links():
    """Mirrored /docs/en-US/ links rewrite to relative .md paths."""
    raw = (
        "See [Claude Code](/docs/en-US/integration/claudecode.md) and "
        "[Pricing](https://mimo.mi.com/docs/en-US/quick-start/faq/token-plan/Plans%26Pricing.md#tier)."
    )
    route_map = {
        "integration/claudecode": "integration/claudecode",
        "quick-start/faq/token-plan/Plans&Pricing": "quick-start/faq/token-plan/plans-and-pricing",
    }
    md = mimo_api._normalize_page(
        raw, "quick-start/summary/first-api-call", route_map=route_map
    )
    assert "[Claude Code](../../integration/claudecode.md)" in md
    assert "[Pricing](../faq/token-plan/plans-and-pricing.md#tier)" in md
