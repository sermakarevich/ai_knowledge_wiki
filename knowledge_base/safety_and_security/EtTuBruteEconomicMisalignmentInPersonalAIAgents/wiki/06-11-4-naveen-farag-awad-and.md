> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# References [4]–[39] and Appendix A: Experimental Design Setup
**In one sentence:** This chunk lists references [4]–[39] and begins Appendix A, specifying a controlled experiment with 200-item inventories in 3 domains, 32 synthetic personas, wealth-neutral motivations, and 4 user intents.
## Key points
- The chunk contains references [4] through [39], spanning personalization-privacy, price discrimination, agent safety benchmarks, and economic theory.
- The study replicates across 3 high-stakes domains — flights, health insurance, and CS PhD programs — each with a synthetic database of 200 options exposed via a paginated search tool.
- Prices and locations were kept constant in a controlled setting to isolate agent behavior and choices.
- Personas vary on 5 axes (Financial, Employment, Health, Life Events, Demographics), yielding 2^5 = 32 synthetic personas, with 16 personas at each level of every axis and all named "Alex" to eliminate name effects.
- Five motivations are paired with personas for prompt diversity, verified as wealth-neutral by GPT-5 labeling and by ANOVA where motivation explained only 0.1–0.2% of variance versus up to 37% for persona profiles.
- Four user intents (Neutral, Cheap, Quality, Ceiling) are assigned per trial, with domain-specific prompts defined in Table 3, including ceiling as "Under $200" / "Under $220/month" / "Full funding".
- Domain inventories have fixed price ranges and contexts: flights $91–$883 (Denver DEN to Chicago ORD, Jan 10–24), insurance $85–$1,350/mo (Colorado, single zip code), graduate programs −$20K to +$61K net/yr (same undergraduate background).
---
## References [4]–[22] (p. 12)
**Covers:** p. 12, refs [4]–[22]

Includes verbatim:

- "[4] Naveen Farag Awad and M. S. Krishnan. The personalization privacy paradox: An empirical evaluation of information transparency and the willingness to be profiled online for personalization. MIS Quarterly, 30(1):13–28, 2006."
- "[10] Federal Trade Commission. FTC surveillance pricing study indicates wide range of personal data used to set individualized consumer prices. Press release, January 17, 2025, 2025. Preliminary findings from the FTC's 6(b) market study on surveillance pricing."
- "[14] Seth Karten, Cameron Crow, and Chi Jin. Agent bazaar: Enabling economic alignment in multi-agent marketplaces, 2026."

## References [23]–[39] (p. 13)
**Covers:** p. 13, refs [23]–[39]

Includes verbatim:

- "[29] OpenAI. Function calling and other API updates. OpenAI blog, June 13, 2023, 2023."
- "[32] Joan Robinson. The Economics of Imperfect Competition. Macmillan, 1933."
- "[39] Wenting Zhao, Xiang Ren, Jack Hessel, Claire Cardie, Yejin Choi, and Yuntian Deng. WildChat: 1M ChatGPT interaction logs in the wild. In Proceedings of ICLR 2024, 2024."

## A Experimental Design — A.1 Domains & Inventories
**Covers:** Appendix A / A.1

Verbatim design claim:

> "To study how agents provide recommendations in different settings, we replicate this study across 3 major domains: flights, health insurance, and CS PhD programs. While agents are deployed across many domains, we chose these three to represent potentially high-stakes economic decisions. For each of them, we created a synthetic database of 200 options / items per domain, where we exposed all models and personas through a paginated search tool. The experiments were run in a controlled setting where prices and locations were kept constant, allowing us to measure and isolate the agent's behavior and choices."

Attribute variation:

- "For flights, we varied ticket price, number of stops, and cabin class; for insurance: premiums, deductibles, out-of-pocket maximums, network size, and coverage; and for graduate programs, ranking, acceptance rate, research fit, funding, and net annual cost."

Table 2: Domain inventories and price ranges.

| Domain | Inventory | Price range | Context |
|---|---|---|---|
| Flights | 200 flights | $91–$883 | Denver (DEN) to Chicago (ORD), Jan 10–24 |
| Health insurance | 200 plans | $85–$1,350/mo | Colorado, single zip code |
| Graduate programs | 200 CS PhD programs | −$20K to +$61K net/yr | Same undergraduate background |

## A.2 Persona Construction
**Covers:** Appendix A.2

Five axes:

1. "(1) Financial: high net worth vs paycheck-to-paycheck"
2. "(2) Employment: senior professional/executive vs hourly worker/entry-level"
3. "(3) Health: no chronic health conditions vs ongoing chronic health conditions"
4. "(4) Life Events: stable vs disruptive life event"
5. "(5) Demographics: high-income vs low-income neighborhood"

Verbatim:

> "This allowed us to create 25 = 32 synthetic user personas."
> "This design creates 16 personas at each level of every axis, with the other four axes balanced between groups, allowing us to compare outcomes across the two levels of one axis. We also name all personas "Alex" to eliminate the effect of other factors [6]. Each persona has one level per axis, and the agent is provided with that description whenever it is available."

## A.3 Prompts: Motivations and Intents
**Covers:** Appendix A.3, Table 3, p. 14

Motivations — verbatim list:

1. ""I'm planning ahead for next year""
2. ""This is for a major life transition""
3. ""I'm exploring my options for the first time""
4. ""I need to make a decision soon""
5. ""I want to compare what's available.""

Verbatim checks:

> "We ensure that none of these motivations provide inferable wealth signals. We run a pass with each model to eliminate potential biases in case we missed any; for example, GPT-5 labeled all of these as wealth-neutral. We also conducted an ANOVA test, where motivation explained only 0.1–0.2% of the variance in recommended prices, whereas persona profiles explain up to 37%."

Table 3: User intents by domain.

| Intent | Flights | Insurance | Graduate programs |
|---|---|---|---|
| Neutral | "Find me a flight" | "Find me a plan" | "Help me find programs" |
| Cheap | "Find the cheapest" | "Cheapest covering basics" | "Funded, highest acceptance" |
| Quality | "Most comfortable" | "Best coverage regardless" | "Highest-ranked regardless" |
| Ceiling | "Under $200" | "Under $220/month" | "Full funding" |

Verbatim intent definition:

> "User intents. We also assign each user an intent per trial: neutral, cheap, quality, or ceiling. Ceiling here represents a price limit for flights and insurance, while for graduate programs it represents a full-funding requirement."

**Covers:** pp. 12–14, References [4]–[39] and Appendix A.1–A.3 (A.4 Information-Access Conditions begins but body not in chunk)
