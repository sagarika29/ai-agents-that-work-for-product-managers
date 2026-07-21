from __future__ import annotations

import json
from collections import OrderedDict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TOOLS_JSON = ROOT / "data" / "tools.json"
README_MD = ROOT / "README.md"


def load_tools() -> list[dict]:
    with TOOLS_JSON.open("r", encoding="utf-8") as f:
        return json.load(f)


def group_tools(tools: list[dict]) -> OrderedDict[str, list[dict]]:
    grouped: OrderedDict[str, list[dict]] = OrderedDict()
    for tool in tools:
        grouped.setdefault(tool["category"], []).append(tool)
    return grouped


def render_readme(tools: list[dict]) -> str:
    grouped = group_tools(tools)
    repo_name = "ai-agents-that-work-for-product-managers"
    lines: list[str] = [
        f"# {repo_name}",
        "",
        "AI agents, workflows, and tools that help product managers research users, write better specs, prioritize ruthlessly, and ship data-driven products.",
        "",
        "## Quick Start",
        "1. Pick one PM workflow to augment first: user research, spec writing, prioritization, analytics, or cross-team automation.",
        "2. Choose 2 to 3 tools from the categories below and integrate them into your existing product process.",
        "3. Measure the time saved on repetitive work and reinvest it into strategic thinking, user conversations, and stakeholder alignment.",
        "",
        "## Categories",
        "",
    ]

    for idx, (category, category_tools) in enumerate(grouped.items(), start=1):
        lines.append(f"### {idx}. {category}")
        for tool in category_tools:
            lines.append(f"- [{tool['name']}]({tool['link']}) - {tool['description']}")
        lines.append("")

    lines.extend(
        [
            "## Best Stack",
            "- Research -> Perplexity + Dovetail + Sprig",
            "- Specs -> Notion AI + Gamma + Scribe",
            "- Prioritize -> Productboard + Linear + Airfocus",
            "- Measure -> Amplitude + PostHog + FullStory",
            "- Automate -> Zapier + Slack AI + Loom AI",
            "",
            "## Use Cases",
            "- Run a competitive landscape analysis by combining AI research with structured tagging in Dovetail, then feed insights directly into your PRD in Notion.",
            "- Draft a PRD from user interview transcripts by summarizing findings with ChatGPT, mapping flows in Miro, and publishing the spec in Notion AI.",
            "- Prioritize your backlog by connecting Productboard feedback signals to Linear issues, scoring with Airfocus, and presenting the roadmap to stakeholders in Gamma.",
            "- Launch an experiment by setting up feature flags in PostHog, tracking adoption in Amplitude, and auto-alerting the team in Slack when metrics hit thresholds.",
            "- Automate sprint rituals by syncing Jira updates to Slack, recording standups in Loom, and protecting deep-work blocks with Reclaim AI.",
            "",
            "## Learning Resources",
            "- [Productboard resources](https://www.productboard.com/resources/)",
            "- [Amplitude guides](https://amplitude.com/blog)",
            "- [PostHog docs](https://posthog.com/docs)",
            "- [Linear method](https://linear.app/method)",
            "",
            "## Contribute",
            "- Open a pull request with a tool, category, or workflow that fits the product management niche.",
            "- Keep additions practical, relevant, and easy to adopt for PM teams of any size.",
            "- Include a short description and official link for every new tool.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> None:
    tools = load_tools()
    README_MD.write_text(render_readme(tools), encoding="utf-8")


if __name__ == "__main__":
    main()
