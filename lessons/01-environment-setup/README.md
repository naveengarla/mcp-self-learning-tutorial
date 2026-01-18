Lesson 01 – Environment Setup
=============================

Objective
---------

Establish a clean, repeatable workstation configuration for MCP development using Python virtual environments and understand the baseline MCP architecture.

Key concepts
------------

- **MCP contract** – clients and servers talk via JSON-RPC; servers expose tools/resources/prompts.
- **FastMCP** – ergonomic Python framework used in later lessons.
- **Isolation** – each server lives in its own virtual environment so dependencies stay reproducible.
- **Logging** – MCP clients (e.g., Claude Desktop) emit per-server logs under `%APPDATA%\\Claude\\logs`.

What you will do
----------------

1. Install Python 3.10+ and confirm `python`/`pip` on PATH.
2. Create a `C:\\src\\codex` workspace (or equivalent) to house MCP projects.
3. Build a helper PowerShell script to create/activate virtual environments.
4. Explore the MCP SDK documentation to understand FastMCP decorators ahead of Lesson 02.

Before you start
----------------

- Windows 11 with virtualization enabled (needed later if you want WSL/containers).
- Admin rights to install Python if it is not already present.
- Familiarity with Git basics (clone, commit, push).

When you finish
---------------

You will have a working folder structure, repeatable venv setup commands, and a basic grasp of the MCP mental model so that later lessons can focus on building tools instead of fighting the environment.
