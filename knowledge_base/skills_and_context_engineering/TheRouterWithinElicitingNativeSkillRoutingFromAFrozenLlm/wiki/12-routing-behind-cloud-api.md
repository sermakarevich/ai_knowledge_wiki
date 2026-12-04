[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Routing Behind a Cloud API
**In one sentence:** Gavel moves to a hosted-API setting by having the provider host the router, shipping the once-trained projections with the model and running glance and verdict inside the provider's existing prefill path so only skills at install time and the routing decision per call cross the API.
## Key points
- Experiments run the backbone locally, while many agents call it through a hosted API, motivating a provider-hosted deployment of Gavel.
- The two projections are trained once per model on a corpus of task–skill pairs with a contrastive loss.
- The trained projections are shipped with the model the way a tokenizer is.
- A client uploads its skills and the provider builds the compressed bank from them in one forward pass each, as it would write a prompt cache.
- On each call the glance runs inside the prefill the provider already performs, reading the hidden states beside the KV cache it keeps for those tokens.
- The verdict then prefills the shortlisted skills off-path, with each skill prefix served from the prompt cache.
- The response carries the chosen skill, or nothing when the verdict abstains, and the gate runs in the same place from the same states.
---
## Local experiments vs hosted deployment
**Covers:** Routing behind a cloud API: limits and discussion

> "Our experiments run the backbone locally, while many agents call it through a hosted API. Gavel moves there by letting the provider host the router."

## Provider-shipped projections
**Covers:** Routing behind a cloud API: limits and discussion

> "The two projections are trained once per model on a corpus of task–skill pairs with a contrastive loss, and shipped with the model the way a tokenizer is."

## Skill installation as prompt cache
**Covers:** Routing behind a cloud API: limits and discussion

> "A client uploads its skills, and the provider builds the compressed bank from them in one forward pass each, as it would write a prompt cache."

## Per-call glance inside prefill
**Covers:** Routing behind a cloud API: limits and discussion

> "On each call the glance runs inside the prefill the provider already performs, reading the hidden states beside the KV cache it keeps for those tokens."

## Off-path verdict and API boundary
**Covers:** Routing behind a cloud API: limits and discussion

> "The verdict then prefills the shortlisted skills off-path, with each skill prefix served from the prompt cache."

> "The response carries the chosen skill, or nothing when the verdict abstains, and the gate runs in the same place from the same states."

> "Nothing crosses the API beyond the skills at installation and the routing decision on each call."
