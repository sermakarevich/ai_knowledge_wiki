> [[index|Wiki]] | [[summary|Summary]]

# Efficient Exact-Product Grocery Retrieval with Catalog-Preserving Query Adaptation — Beginner

## What is this about?

- A shopper picks items in a store for an online grocery order.
- The customer asks for one exact product.
- That product has one size, flavor, and recipe.
- Other products can share the same brand, color, and package design.
- The shopper may not scan a barcode.
- A model is a computer program trained with examples.
- A model can read a picture and return a list of numbers for it.
- An embedding is that list of numbers.
- A catalog is the list of products sold online.
- Each catalog product has a clear product picture.
- A query is a shopper photo used for searching.
- The system compares the query embedding with catalog embeddings.
- The system returns matching catalog products in order.
- The first result must be the exact product.
- The correct size, flavor, and recipe all matter.
- A close but different product is a wrong answer.

## Why does it matter?

- Shopper photos are taken in real stores.
- Lighting, camera angle, background objects, hidden parts, and scale can change the photo.
- Catalog pictures are much more standard.
- Most of the change is in the shopper photo.
- The paper therefore changes only the shopper-photo side.
- The catalog side stays unchanged.
- Many systems change both sides during training.
- Changing the catalog side changes every catalog embedding.
- Every stored catalog embedding must then be made again.
- Making all 138,188 test catalog embeddings again took 35.7 minutes.
- Avoiding that work makes model updates simpler.
- A new product can be processed on its own.
- Existing catalog embeddings can stay in place.
- A fast answer helps a shopper during picking.
- The fast process took 29.94 milliseconds per query.
- A millisecond is one thousandth of a second.

## How does it work (in plain steps)?

- Step 1 is to choose a strong starting model.
- Pretrained means trained before this study on other data.
- The authors chose a pretrained model named SigLIP2-L.
- Step 2 is to process each catalog picture once.
- That model is then kept unchanged on the catalog side.
- Each catalog picture becomes an embedding with 1,024 numbers.
- All catalog embeddings are stored for searching.
- Step 3 is to prepare the shopper photo.
- A fixed tool removes the background.
- The picture is resized to a standard size.
- Step 4 is to process the shopper photo separately.
- This side starts from the same pretrained model.
- LoRA means adding small trainable parts to a trained model.
- Small LoRA parts are added in the final layers of the shopper side.
- Three new trainable layers are also added at the end of the shopper side.
- Step 5 is training with matched picture pairs.
- Each pair has one shopper photo and the correct catalog picture.
- Training moves the shopper embedding closer to the correct catalog embedding.
- Training also moves it away from wrong catalog embeddings.
- A training step is one round of updating trainable parts.
- Training used 8,000 steps.
- Only the shopper side changed during training.
- A hard negative is a wrong product that looks very similar.
- Hard negatives were chosen from products near the correct product in catalog numbers.
- Those wrong products were put into the same training groups.
- This forced the model to learn size, flavor, and recipe differences.
- Step 6 is normal use.
- The shopper photo becomes one embedding with 1,024 numbers.
- The computer compares that embedding with all catalog embeddings.
- The closest catalog products are returned first.
- Step 7 is an optional extra check.
- Reranking means putting a short list in a new order.
- A picture-and-text model can rerank the first 10 results.
- That model was Gemini 2.5 Flash.
- This extra check is not used in the fast process.

## Where can this be used?

- It can help a shopper find an exact item from a photo.
- It can help when a barcode is not scanned.
- It can help check that the picked item is correct.
- It can help compare a requested item with a possible replacement.
- It can link a photographed food item to nutrition, allergy, and health information.
- It can support adding one new product to the catalog.
- It can support updating the shopper-photo model without new catalog embeddings.
- The same trained system was also tested at two other retailers, with unseen products and unchanged catalog embeddings.

## Conclusions & takeaways

- Before shopper-side training, the exact product was first in 82.91% of cases.
- After shopper-side training, it was first in 85.64% of cases.
- That is about 86 correct first answers in 100 cases.
- The main test used 6,172 shopper photos of products not used in training.
- The search contained 138,188 catalog products.
- The exact product was in the first five results in 95.88% of cases.
- The exact product was in the first ten results in 96.82%.
- The fast process took 29.94 milliseconds per query.
- Optional reranking raised the first-answer score to 90.5%.
- That is about 91 correct first answers in 100 cases.
- Optional reranking took about 2.68 seconds per query.
- The gain from reranking was smaller for this system because the fast system was already strong.
- Hard negatives improved the score by 1.66 points in one separate test against random wrong products.
- In one matched test, a trainable catalog scored 85.64% and an unchanged catalog scored 85.50%.
- That test used one training run, so it does not prove the two choices are always equal.
- Keeping the catalog unchanged avoids making all catalog embeddings again.
- Making them again took 35.7 minutes in the test.
- Adding one new product took 15.55 milliseconds.
- At Retailer B, the exact product was first in 82.17% of cases.
- At Retailer C, the exact product was first in 88.02% of cases.
- Other tested systems were used as released and did not receive the same grocery training.
- Their score gaps are therefore not effects of the method alone.
- Loose blueberries, strawberries, and pineapple are hard to tell apart across product entries.
- Written product details, shelf position, and store stock information may help in such cases.
- Results were weaker on cluttered shelf photos than a system made for shelf photos.
- The main lesson is to train only the shopper-photo side and keep catalog embeddings in place.
- This gives a fast first answer in most test cases.
- It also avoids repeating work for the whole catalog.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Catalog | The list of products that can be searched |
| Query | A shopper photo used as the search input |
| Model | A computer program trained with examples |
| Embedding | A list of numbers produced from a picture |
| Pretrained | Trained before this study on other data |
| Frozen | Kept unchanged during training or updating |
| LoRA | A method that adds small trainable parts to a trained model |
| Hard negative | A wrong product that looks very similar to the correct product |
| R@1 | The share of cases where the exact product is the first result |
| Reranking | Putting a short list of results in a new order |
| Latency | The time taken to answer one search |
| Index | A stored searchable list of catalog embeddings |
