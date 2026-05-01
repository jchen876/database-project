# AI Usage

## Tools Used

**Claude Code** (Anthropic) — an AI-powered CLI coding assistant integrated into the development environment.

## Tasks AI Assisted With

- **Database schema design** — Claude helped design the relational schema (table names, primary keys, foreign keys, the `MediaTags`/`MediaGenres` junction tables for many-to-many relationships) and validated that it matched the assignment rubric.
- **Jinja2 templates** — Claude Code assisted with the HTML template structure for the add/edit form, the media list, the delete confirmation page, and the report page.


## How AI Output Was Verified and Modified

- The database schema was reviewed against the assignment rubric and adjusted (e.g., moving from a single `genre_id` FK to a many-to-many `MediaGenres` junction table to allow multiple genres per entry).
- SQLAlchemy ORM queries in the report filter were tested against real data in the SQLite database to confirm correct filtering behavior.
- Index choices were reviewed against the actual queries in `routes/report.py` and `routes/media.py` to confirm each index directly supports a query that runs on every page load or filter submission.
- The `SERIALIZABLE` isolation level choice was verified against the SQLAlchemy SQLite dialect documentation to confirm it maps to `BEGIN IMMEDIATE` transactions.
- AI-generated code that was unclear or incorrect was identified, corrected, and re-tested before being kept in the project.
