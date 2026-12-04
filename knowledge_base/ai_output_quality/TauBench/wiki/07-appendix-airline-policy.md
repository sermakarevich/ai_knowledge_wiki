> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix: Airline Policy (Book, Modify, Cancel, Refund) and Data Generation Start

**In one sentence:** The τ-airline agent policy lays out strict rules for booking, modifying, cancelling and compensating flight reservations (several of which the API does not enforce, so the agent must check them itself), and the appendix then begins the Stage II data-generation code for the users database.

## Key points
- Booking: a reservation holds at most 5 passengers, all on the same flights and cabin; the agent must collect first name, last name and date of birth for each, and payment is capped at one travel certificate, one credit card and three gift cards, all already in the user profile.
- Free checked bags depend on membership and cabin (regular: 0/1/2 for basic economy/economy/business; silver: 1/2/3; gold: 2/3/3); each extra bag costs $50.
- Travel insurance costs $30 per passenger and gives a full refund on cancellation for health or weather reasons; it must be offered at booking and cannot be added later.
- Modification: basic economy flights cannot be modified; other reservations can change flights but not origin, destination or trip type. Cabin can change for all reservations, but only for the whole reservation, and the user pays the price difference.
- Bags can be added but not removed; the number of passengers cannot change ("even a human agent cannot assist with" it).
- Cancellation: allowed within 24 hours of booking or if the airline cancelled; otherwise basic economy/economy need insurance with the condition met, and business can always be cancelled. Only whole, unflown trips can be cancelled; refunds go to original payment methods in 5 to 7 business days.
- The API does not check the modify and cancel rules, so "the agent must make sure the rules apply before calling the API".
- Compensation: a certificate of $100 × passengers for cancelled flights, or $50 × passengers for delayed flights (after changing or cancelling), only for silver/gold members, insured users or business flyers, and only if the user complains and explicitly asks.

---

## Book flight
- The agent must first obtain the user id, then ask for the trip type, origin and destination.
- **Passengers:** at most five per reservation. The agent collects first name, last name and date of birth for each passenger. All passengers must fly the same flights in the same cabin.
- **Payment:** each reservation can use at most one travel certificate, at most one credit card, and at most three gift cards. The remaining amount of a travel certificate is not refundable. All payment methods must already be in the user profile "for safety reasons".
- **Checked bag allowance** (free bags per passenger):

| Membership | Basic economy | Economy | Business |
|---|---|---|---|
| Regular | 0 | 1 | 2 |
| Silver | 1 | 2 | 3 |
| Gold | 2 | 3 | 3 |

  Each extra bag is $50.
- **Travel insurance:** the agent should ask if the user wants to buy it. It is $30 per passenger and enables a full refund if the user needs to cancel the flight for health or weather reasons.

## Modify flight
- The agent must first obtain the user id and the reservation id.
- **Change flights:** basic economy flights cannot be modified. Other reservations can be modified without changing origin, destination and trip type. Some segments can be kept, but their prices are not updated to the current price. "The API does not check these for the agent, so the agent must make sure the rules apply before calling the API!"
- **Change cabin:** all reservations, including basic economy, can change cabin without changing the flights. The user pays the difference between current and new cabin. Cabin must be the same across all flights in a reservation; changing one segment only is not possible.
- **Change baggage and insurance:** the user can add but not remove checked bags. Insurance cannot be added after initial booking.
- **Change passengers:** passengers can be modified but their number cannot. "This is something that even a human agent cannot assist with."
- **Payment:** if flights are changed, the user must provide one gift card or credit card as payment or refund method. The agent should ask for it.

## Cancel flight
- The agent must first obtain the user id, the reservation id, and the reason for cancellation (change of plan, airline cancelled flight, or other reasons).
- All reservations can be cancelled within 24 hours of booking, or if the airline cancelled the flight. Otherwise, basic economy or economy can be cancelled only if travel insurance was bought and the condition is met, and business flights can always be cancelled. "The rules are strict regardless of the membership status." The API does not check these, so the agent must.
- The agent can only cancel the whole trip, and only if unflown. If any segment is used, the agent cannot help and a transfer is needed.
- The refund goes to the original payment methods in 5 to 7 business days.

## Refund (compensation)

| Situation | Who is eligible | Gesture | Amount |
|---|---|---|---|
| Complains about cancelled flights | silver/gold member, or has travel insurance, or flies business | certificate, after confirming the facts | $100 × number of passengers |
| Complains about delayed flights and wants to change or cancel | same | certificate, after confirming facts and after changing or cancelling | $50 × number of passengers |

- Do not offer these proactively; only when the user complains and explicitly asks for compensation.
- Do not compensate if the user is a regular member, has no travel insurance, and flies (basic) economy.

## B.2 Stage II: data generation (start)
- The appendix shows the Python code that generates the users database in τ-retail. As stated in the paper, the code is "mostly generated by gpt-4 with some minor human editing"; more code is at https://github.com/sierra-research/tau-bench.
- The authors executed the code and used gpt-4 to refine it for a few initial iterations, then manually polished minor details.
- The code uses the `random` package to sample numeric and categorical entries (dates, prices, flight cabins) and samples textual entries (product types, last names) from LM-generated lists. This allows scalable generation (e.g. 10,000 users if needed) with minimal human effort.
- Code shown in this chunk:
  - `cities_info`: 20 US cities (New York, Los Angeles, Chicago, … Washington) each with a state and zip-code range for realism.
  - `first_names` and `last_names`: 30 each.
  - `generate_address()`: random street from 20 streets, address1 number 100–999, "Suite" 100–999, zip drawn from the city's range, country "USA".
  - `poisson_sample(lam, max_val)`: rejection sampling so the Poisson sample is non-zero and below `max_val`.
  - `generate_payment_method_id(source)`: ids like `credit_card_NNNNNNN`, retried if already used by any user.
  - `payment_method()`: draws `poisson_sample(1, 5)` methods from credit_card (visa/mastercard, random last four), paypal, and gift_card (balance random 0–100); duplicates of the same type (or same card brand) are skipped.

**Covers:** Appendix B.1 airline policy (Book flight, Modify flight, Cancel flight, Refund) and the beginning of B.2 Stage II data generation code (pages 18–21).
