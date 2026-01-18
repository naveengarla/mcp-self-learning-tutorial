Exercises – Extend the CSV Server
=================================

1. **Role filter**
   - Add an optional `role` parameter to `count_employees`.
   - Update helper functions to support the third filter.

2. **Top N countries**
   - Create a new tool `top_countries(limit: int = 5)` that returns a sorted list of `(country, count)`.
   - Decide on an appropriate JSON schema (list of objects vs dict).

3. **Prompt for leadership**
   - Register a prompt template `leadership_snapshot` that chains `count_by_country_and_skill`.
   - Format the message so Claude returns a bulletized executive summary.

4. **Data refresh**
   - Write a short SOP describing how to update `employees.csv` safely (version control, schema review, validation).

5. **Stretch goal**
   - Export the CSV server as a Docker image that runs `server.py` on start.

Document your answers and commit them along with code changes when you push to GitHub.
