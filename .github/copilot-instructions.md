# Copilot instructions

## Workspace state
- The workspace root currently contains an empty `python-basics/` directory and a root `venv/`; no application source, tests, README, dependency manifest, or project configuration was discoverable outside the environment.
- Do not infer an architecture, package layout, framework, or application behavior from the directory name alone. Re-check the repository as files are added and update these instructions with verified patterns.
- Treat `venv/` as local environment state, not project source. Do not inspect, edit, or commit its installed packages as part of application changes.
- No repository-level Git metadata was present at the workspace root during this analysis.

## Build and test workflow
- The available VS Code tasks are `mvn -B verify` (`verify`) and `mvn -B test` (`test`), but no `pom.xml` was found. These tasks are not currently supported by the visible workspace contents; confirm the project build configuration before relying on them.
- No Python test runner, lint, formatting, or application run command can currently be established from project files. Discover and follow the project's declared tooling when source/configuration is added rather than inventing commands.

## Change guidance
- Keep future code and project configuration under the intended project directory unless existing files establish a different layout.
- Before making a change, inspect the relevant source, tests, and dependency/configuration files together; this workspace currently provides no examples of project-specific conventions or component boundaries.
- When adding or changing behavior, locate the project's existing tests and follow their imports, fixtures, and execution configuration. Do not assume `pytest`, `unittest`, or a particular package layout without evidence.
- Update this document when real source, architecture, integrations, or verified developer workflows become available; replace these workspace-state notes with concrete examples from those files.
