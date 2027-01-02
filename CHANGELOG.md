# Changelog

This file summarizes user-facing changes from the original repository commit to the current `master` branch. The repository has no release tags, so this changelog identifies the current branch snapshot rather than assigning an unverified version number.

## Current master — 2027-01-02

Compared with the original baseline ([`e216b62`](https://github.com/aniket-patil-dev/roadtaxTracker/commit/e216b6210dbd4d593a039417df32dfb317108257)).

### Added

- A desktop application for tracking vehicle road-tax expiry dates and renewal preparation, with records stored locally in SQLite.
- Vehicle status tracking for driver notification, inspection completion, and road-tax renewal.
- Bulk updates for selected vehicles, editing existing expiry dates, and deleting selected records.
- Expiry-based listing and sorting, plus generation of sample Singapore-style vehicle plates and CSV data.
- Unit and GUI integration tests, GitHub Actions workflows for Linux and Windows, and Ruff linting/formatting checks.

### Changed

- Reorganized the original application into a `src/` package, separating the GUI, controller, database models, and vehicle-generation code.
- Migrated dependency management from Pipenv to `uv`, added a lockfile, and updated the supported Python configuration to Python 3.12 or newer.
- Updated the interface and data-refresh behavior to support the reorganized application and multi-vehicle workflows.

### Fixed

- Corrected multi-row update handling so selected vehicles are updated together.
- Fixed UI display/selection behavior and import and file-path issues encountered during the application and test-suite reorganization.
