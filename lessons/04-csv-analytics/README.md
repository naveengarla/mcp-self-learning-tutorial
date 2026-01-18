Lesson 04 – CSV Analytics Server
================================

Objective
---------

Turn a static CSV “employee database” into a useful MCP toolset with aggregated statistics and prompt templates. This demonstrates how to expose structured data safely to AI clients.

Capabilities
------------

- `count_employees(country, skill)` – filtered counts.
- `list_countries()`, `list_skills()` – discover valid filter values.
- `count_by_country()`, `count_by_skill()` – grouped stats.
- `count_by_country_and_skill()` – nested breakdown for dashboards.
- Prompt templates for common questions (country summary, skill summary, country+skill query).

What you learn
--------------

- Reading CSV data per request keeps the server stateless.
- Tool schemas stay stable when the dataset schema is stable.
- Prompt templates encode best-practice tool usage for end users.
- Claude Desktop’s MCP panel can run multiple servers simultaneously.

<img width="1920" height="1140" alt="image" src="https://github.com/user-attachments/assets/01283f42-e96e-479c-9525-8a18fe5ff176" />
