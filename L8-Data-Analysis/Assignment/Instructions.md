# Air quality data analysis

Answer each question with code or a chart, and 2–3 sentences explaining what you found.

 
Q1 — Is there a seasonal pattern, and is it the same everywhere?

Hint: df.pivot_table(index='area', columns='month', values='aqi_value'), then compare the worst and best month per city and per region.

A2 — Is air quality getting better or worse?

Hint: the data ends in April 2025, so compare only the same months across years (e.g. Jan–Apr), grouped by area and year.

A3 — Do cities' pollution levels move together?

Hint: df.pivot_table(index='date', columns='area', values='aqi_value').corr() — use correlation, not covariance.
