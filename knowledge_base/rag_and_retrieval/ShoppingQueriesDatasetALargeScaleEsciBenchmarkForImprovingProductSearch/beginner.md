> [[index|Wiki]] | [[summary|Summary]]

# Shopping Queries Dataset: A Large-Scale ESCI Benchmark for Improving Product Search — Beginner

## What is this about?

This paper shares a large set of shopping searches.
A search is the words a shopper types into a store.
The set has about 130,000 different searches.
The searches are in English, Spanish, and Japanese.
Each search comes with a list of products.
Each product has a title and a short description.
Each product also has a brand and a color.
Trained people read each search and each product.
They gave each pair one of four fit marks.
The four marks are Exact, Substitute, Complement, and Irrelevant.
Exact means the product fits all parts of the search.
Substitute means the product can replace what was asked for.
Complement means the product can be used with the right item.
Irrelevant means the product does not fit the search.
Each pair was checked by at least three people.
The most common mark became the final mark.
The paper also sets three clear tests for computer programs.

## Why does it matter?

Online stores need to show the right products first.
Shoppers stop looking when the first results are wrong.
This is worse on small phone screens.
This is worse when the shopper hears results by voice.
Simple yes or no marks are not enough for shopping.
A charger is not the same as a phone.
But it can still help a person who typed phone.
Old tests often used easy and common searches.
Current programs already do well on those easy searches.
So the authors picked hard searches.
These are searches where old programs made mistakes.
Examples are searches with the word without.
Examples are searches with sizes and materials.
A shared hard set lets all teams compare results.
Better comparison leads to better store search.

## How does it work (in plain steps)?

Step 1: Collect real searches from shoppers.
Step 2: Keep searches that are hard for old programs.
Step 3: Remove searches that already have perfect results.
Step 4: Keep searches with negations and details.
Step 5: For each search, collect up to 40 products.
Step 6: Show each product page to trained people.
Step 7: Ask them to pick Exact, Substitute, Complement, or Irrelevant.
Step 8: Collect at least three marks for each pair.
Step 9: Use the most common mark as the final mark.
Step 10: Check 100 cases per language with extra care.
Step 11: Agreement was 91 percent on all four marks.
Step 12: Agreement rose above 96 percent for Exact against the rest.
Step 13: Split the searches into groups for learning and testing.
Step 14: Use 70 percent for learning.
Step 15: Use 15 percent for public testing.
Step 16: Use 15 percent for private testing.
Step 17: Test 1 asks the program to sort products by fit.
Step 18: Exact comes first.
Step 19: Substitute comes next.
Step 20: Complement comes next.
Step 21: Irrelevant comes last.
Step 22: A score checks if the order is good.
Step 23: Test 2 asks the program to guess the right mark.
Step 24: Test 3 asks the program to find only Substitutes.
Step 25: Simple first programs are tested to set a starting point.
Step 26: Stronger learning programs beat simple word match on sorting.

## Where can this be used?

It can be used to improve search in online stores.
It can be used to test search in three languages.
It can be used to teach programs about negations.
It can be used to teach programs about sizes and materials.
It can be used to find replacement products when stock is out.
It can be used to avoid showing unrelated products first.
It can be used in voice shopping tools.
It can be used in phone shopping apps.
It can be used in research contests and school projects.

## Conclusions & takeaways

The paper gives a large and carefully checked data set.
It focuses on hard real searches in three languages.
It uses four fit marks that suit shopping.
It defines three clear tests with starting scores.
Learning programs beat simple word match on sorting.
Sorting scores were around 0.85 against 0.56 for simple match.
Guessing the four marks is still hard.
Scores for guessing marks leave much room to improve.
This set can guide safer and more useful store search.

## Jargon decoder

| Term | Plain definition |
| --- | --- |
| Query | The words a shopper types to find a product |
| Product search | A tool that shows products for typed words |
| Relevance mark | A note that says how well a product fits a search |
| Exact | A product that fits all parts of the search |
| Substitute | A product that can replace the asked item |
| Complement | A product that is used together with the right item |
| Irrelevant | A product that does not fit the search |
| Ranking | Putting products in order from best fit to worst fit |
| Classification | Giving each pair the correct fit mark |
| Benchmark | A shared set and tests used to compare programs |
