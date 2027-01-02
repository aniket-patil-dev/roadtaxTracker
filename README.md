# Singapore Road-Tax Tracker

A desktop application for tracking Singapore vehicle road-tax expiry dates and renewal preparation. It stores records locally in SQLite and does not connect to LTA or any online service.

## Features

- View vehicles and their expiry dates, ordered by expiry.
- Track whether the driver has been informed, inspection is complete, and road tax has been renewed.
- Update multiple selected vehicles in one operation.
- Revise an existing vehicle's expiry date or delete selected records.
- Generate sample Singapore-style car and goods-vehicle plate numbers for development.

When an update is saved, the selected vehicle's expiry date is advanced by 182.5 days (approximately six months).

## Version 3 highlights

- Reorganized the application into a `src/` package layout, separating the Tkinter UI, controller, SQLite/Peewee model, and vehicle-number generator.
- Migrated dependency management from Pipenv to `uv`, with a locked dependency file and Python 3.12 configuration.
- Fixed multi-row update handling and made UI, import, and file-path adjustments.
- Added unit and GUI integration tests, GitHub Actions test workflows for Linux and Windows, and Ruff formatting checks.

## Requirements

- Python 3.12 or newer
- [`uv`](https://docs.astral.sh/uv/)
- Tkinter (usually included with Python; some Linux distributions package it separately)

## Setup and run

From the repository root:

```sh
uv sync --locked
```

For a fresh checkout, create a local demo database with 100 generated vehicle records:

```sh
uv run --locked --project . --directory src python -m app.vehicle_generator.vehicle_generator
```

Then start the desktop application:

```sh
uv run --locked --project . --directory src python -m app.gui.roadtax_tracker
```

The database is stored at `src/app/store/roadtax.db`. The generator also writes `src/app/store/roadtax.csv`; running it again adds another 100 records to the database and replaces that CSV file. Keep a backup of your database before making changes to generated data.

## Using the application

- The main table lists vehicle ID, plate number, expiry date, and the informed, inspected, and renewed statuses. It is sorted by expiry date.
- The **day(s)** field controls the expiry listing and defaults to `30`; changing the value refreshes the table.
- Select one or more rows, set the status checkboxes, and click **Update** to save the selected records. Saving advances their expiry dates by about six months.
- Use **Add / Edit** to change the expiry date for an existing plate, or **Delete** to remove selected records. The UI does not currently provide a CSV import or a manual flow for creating a new vehicle; generated records can be used to seed the local database.

The generated plates and expiry dates are sample data only. Verify all vehicle and renewal information independently before relying on it.

## Tests

Run the test suite from the repository root. On Linux without a display, use Xvfb (as the GitHub Actions workflow does):

```sh
# Desktop session, or Windows
uv run --locked --project . --directory src python -m unittest discover -s ../tests

# Headless Linux
xvfb-run -a uv run --locked --project . --directory src python -m unittest discover -s ../tests
```

## Contributing

Bug reports and feature requests are welcome. See [Contribution.md](Contribution.md) for the pull-request guidelines.