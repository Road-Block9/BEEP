# Notes
- City alias lookup was case-sensitive, causing valid aliases to be missed.
- Experience parsing selected the last number instead of the minimum.
- Deduplication compared raw fields, allowing case and formatting variants through.
- Fixed these issues using normalized comparisons and minimum experience extraction.
- Added reusable search with city, role and fresher filters, sorted newest first.
- Exposed search through a lightweight Flask REST API.
- Discarded duplicate records from feed results and replaced faulty comparison logic.
- Preserved the original tests and dataset; added search and API regression tests.
