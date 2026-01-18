MCP Self-Learning Tutorial
==========================

This repository is a self-paced workshop for first-time architects who want to understand the Model Context Protocol (MCP) by building working servers and integrating them with MCP-aware clients such as Claude Desktop.

Repo layout
-----------

- `LEARNING_PATH.md` – suggested order, prerequisites, and progress tracker.
- `lessons/01-environment-setup` – prep the workstation, Python tooling, and MCP mental model.
- `lessons/02-hello-mcp` – build a hello-world server with one tool.
- `lessons/03-claude-desktop` – wire the server into Claude Desktop and debug issues.
- `lessons/04-csv-analytics` – expand into a CSV-backed analytics server with grouped counts and prompts.

Each lesson folder contains:

- `README.md` – concept brief, architecture notes, and diagrams/links.
- `lab.md` – step-by-step instructions with expected outputs.
- `exercise.md` – self-check tasks to complete before moving on.
- `server/` (when applicable) – reference code and sample assets.

How to use
----------

1. Start with `LEARNING_PATH.md`, check prerequisites, and schedule your study sessions.
2. Work through each lesson’s `README.md` to understand the why.
3. Follow `lab.md` commands in your terminal/editor of choice.
4. Attempt the `exercise.md` tasks without looking at the reference solution, then compare.
5. Copy the lesson server folders into your own projects or Claude config when you are ready to test.

License
-------

Public domain / CC0. Use it however you like inside or outside your organization.
