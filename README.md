# PDF Reading-Order Engine

A rule-based PDF layout reconstruction project. It extracts positioned text fragments and reconstructs a logical reading sequence, with an emphasis on multi-column pages, line grouping, paragraph text, hyphenation and sentence boundaries. It does not generate speech and contains no TTS or ML model integration.

## Architecture

- **Frontend:** React 19, Vite, JavaScript
- **Backend:** Python, Flask REST API
- **PDF extraction:** pypdf
- **Reading-order core:** custom deterministic Python algorithms in `app/reading_engine/`
- **Persistence:** PostgreSQL, SQLAlchemy, Flask-Migrate/Alembic
- **Background processing:** Celery with Redis broker/result backend

## Reading-order pipeline

1. pypdf extracts text fragments and their page coordinates.
2. `group_lines` groups fragments by vertical proximity and orders fragments horizontally.
3. `detect_columns` uses a geometric gutter heuristic to identify a two-column layout.
4. `join_lines` normalizes spacing and repairs line-break hyphenation.
5. `sentence_segments` emits deterministic sentence boundaries.

This is a heuristic baseline, not a claim of universal PDF layout accuracy. Complex tables, rotated text, scanned PDFs requiring OCR, and unusual multi-column layouts need additional handling.

## Local setup

Install Python dependencies from `requirements.txt`, install Node dependencies in `frontend/`, configure PostgreSQL and Redis, copy `.env.example` to `.env`, run migrations, start the Flask app and Celery worker, then start the Vite development server. The exact commands and environment values should be checked against your local setup.

## Validation

The proposed benchmark target is at least 95% pairwise reading-order accuracy on a synthetic corpus of PDFs with known expected order. This target has not been established as achieved; add the corpus and automated benchmark tests before claiming it.

## Licence

See `LICENSE` for the MIT licence covering original project code. Review third-party dependency and asset licences separately.
