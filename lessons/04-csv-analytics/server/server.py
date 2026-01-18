import csv
from pathlib import Path
from typing import Iterable

from mcp.server.fastmcp import FastMCP


BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "employees.csv"

mcp = FastMCP("employee-csv")


def _load_rows() -> list[dict[str, str]]:
    with DATA_PATH.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return [row for row in reader]


def _matches(value: str, expected: str | None) -> bool:
    if expected is None or expected.strip() == "":
        return True
    return value.strip().lower() == expected.strip().lower()


def _filter_rows(
    rows: Iterable[dict[str, str]],
    country: str | None,
    skill: str | None,
) -> list[dict[str, str]]:
    results: list[dict[str, str]] = []
    for row in rows:
        if _matches(row.get("country", ""), country) and _matches(
            row.get("skill", ""), skill
        ):
            results.append(row)
    return results


@mcp.tool()
def count_employees(country: str | None = None, skill: str | None = None) -> int:
    """Count employees matching optional country and skill filters."""
    rows = _load_rows()
    return len(_filter_rows(rows, country, skill))


@mcp.tool()
def list_countries() -> list[str]:
    """List unique countries in the dataset."""
    rows = _load_rows()
    values = sorted({row.get("country", "").strip() for row in rows if row.get("country")})
    return values


@mcp.tool()
def list_skills() -> list[str]:
    """List unique skills in the dataset."""
    rows = _load_rows()
    values = sorted({row.get("skill", "").strip() for row in rows if row.get("skill")})
    return values


@mcp.tool()
def count_by_country() -> dict[str, int]:
    """Count employees grouped by country."""
    rows = _load_rows()
    counts: dict[str, int] = {}
    for row in rows:
        country = row.get("country", "").strip()
        if not country:
            continue
        counts[country] = counts.get(country, 0) + 1
    return dict(sorted(counts.items()))


@mcp.tool()
def count_by_skill() -> dict[str, int]:
    """Count employees grouped by skill."""
    rows = _load_rows()
    counts: dict[str, int] = {}
    for row in rows:
        skill = row.get("skill", "").strip()
        if not skill:
            continue
        counts[skill] = counts.get(skill, 0) + 1
    return dict(sorted(counts.items()))


@mcp.tool()
def count_by_country_and_skill() -> dict[str, dict[str, int]]:
    """Count employees grouped by country, then skill."""
    rows = _load_rows()
    counts: dict[str, dict[str, int]] = {}
    for row in rows:
        country = row.get("country", "").strip()
        skill = row.get("skill", "").strip()
        if not country or not skill:
            continue
        if country not in counts:
            counts[country] = {}
        counts[country][skill] = counts[country].get(skill, 0) + 1
    return {k: counts[k] for k in sorted(counts)}


@mcp.prompt(
    name="count_by_country_skill",
    title="Count By Country And Skill",
    description="Template to count employees by country and skill.",
)
def prompt_count_by_country_skill(country: str, skill: str) -> list[dict[str, str]]:
    return [
        {
            "role": "user",
            "content": (
                "Use count_employees with country '{country}' and skill '{skill}'."
            ).format(country=country, skill=skill),
        }
    ]


@mcp.prompt(
    name="country_summary",
    title="Country Summary",
    description="Template to list employee counts by country.",
)
def prompt_country_summary() -> list[dict[str, str]]:
    return [
        {
            "role": "user",
            "content": "Use count_by_country.",
        }
    ]


@mcp.prompt(
    name="skill_summary",
    title="Skill Summary",
    description="Template to list employee counts by skill.",
)
def prompt_skill_summary() -> list[dict[str, str]]:
    return [
        {
            "role": "user",
            "content": "Use count_by_skill.",
        }
    ]


if __name__ == "__main__":
    mcp.run()
