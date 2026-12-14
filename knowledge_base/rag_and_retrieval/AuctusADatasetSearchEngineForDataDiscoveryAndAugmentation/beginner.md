> [[index|Wiki]] | [[summary|Summary]]

# **Auctus: A Dataset Search Engine for** **Data Discovery and Augmentation** — Beginner

## What is this about?

Auctus is a free tool for finding tables of facts.
A table is rows and columns of facts.
Many tables are placed online by cities.
Many tables are placed online by governments.
Many tables are placed online by scientists.
These tables are spread across many websites.
Normal search looks only at short notes about a table.
Those notes are often missing.
Those notes are often wrong.
Auctus reads what is inside each table.
It lets you search by words.
It lets you search by place.
It lets you search by time.
It finds tables that can be joined together.
It finds tables that can be stacked together.
You can look at a small sample before you use a table.
You can download a new larger table.

## Why does it matter?

Useful facts are hard to find.
They sit in many separate places.
Short notes do not tell what is inside a table.
You may miss a table that could help you.
You may trust a note that is wrong.
Auctus checks the true content of each table.
It saves time spent on manual search.
It helps you see if a table fits your place.
It helps you see if a table fits your time.
It helps you add more rows to your table.
It helps you add more facts to each row.
Better tables can improve a prediction.
Better tables can improve a report.

## How does it work (in plain steps)?

1. The tool collects tables from open sources.
2. A source is a website that shares tables.
3. Supported sources include Socrata and Zenodo.
4. Supported sources include World Bank Open Data.
5. You can also upload your own table.
6. Profiling means reading a table to learn what is inside it.
7. The tool runs profiling on each table.
8. It learns the kind of each column.
9. A column kind is text or number or place or date.
10. It counts how often each value appears.
11. It finds the mean of numbers.
12. The mean is the average value.
13. It finds the range of dates.
14. It finds the range of places.
15. It stores a short summary of each table.
16. It does not store the full table for search.
17. An index is a list built for fast search.
18. The tool builds an index from all summaries.
19. You type words into a search box.
20. You can draw a box on a map.
21. You can pick a time period.
22. You can filter by source.
23. You can filter by column kind.
24. The tool returns matching tables.
25. Each match shows a short preview.
26. The preview shows the source.
27. The preview shows column names.
28. The preview shows column kinds.
29. The preview shows a few rows.
30. The preview shows simple counts.
31. The preview shows a map for place data.
32. You pick one match.
33. You choose how to combine it with your table.
34. You download the combined table.

## Where can this be used?

City planning can use it.
Research can use it.
Business reports can use it.
One example is bike trip planning.
The first table had bike counts for one month.
The first table had daily high temperatures.
A prediction from this table was weak.
The tool found bike counts for more months.
The tool found daily rainfall facts.
The new table gave a much better prediction.
One example is conflict research.
The first table had conflict counts by area and season.
The tool found a second table about protests.
The tool found a second table about other unrest events.
The researcher checked the sample and the map.
The researcher combined the two tables.
The combined table helped test a new question.

## Conclusions & takeaways

Auctus searches inside tables, not only short notes.
It supports words, place, and time in one search.
It finds tables that can be joined or stacked.
Previews help you judge fit before download.
Combined tables can improve predictions.
Type checks still need human review.
More sources can be added over time.

## Jargon decoder

| Term | Plain definition |
| --- | --- |
| Dataset | A table of facts made of rows and columns. |
| Metadata | Short notes written about a table. |
| Profiling | Reading a table to learn what is inside it. |
| Index | A list built from summaries for fast search. |
| Query | Words and filters you enter to search. |
| Join | Adding new facts to each row from a second table. |
| Union | Stacking rows from two tables into one table. |
| Spatial search | Search limited to tables about a chosen place. |
| Temporal search | Search limited to tables about a chosen time. |
| Provenance | A record of where a table came from and what changed. |
