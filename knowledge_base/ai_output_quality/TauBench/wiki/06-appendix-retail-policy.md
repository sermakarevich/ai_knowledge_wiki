> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Retail agent policy (appendix)

**In one sentence:** The appendix gives the exact exchange tool code and the full retail policy text (authentication, confirmation before database changes, one tool call at a time, and strict rules per order status), plus the start of the airline policy.

## Key points
- The agent must authenticate the user at the start (user id via email, or name + zip code), even if the user already gives a user id.
- Only one user per conversation is allowed; requests about any other user must be denied.
- Before any consequential database update (cancel, modify, return, exchange) the agent must list the action details and get an explicit "yes".
- The agent makes at most one tool call at a time and must not talk to the user in the same turn as a tool call; it must not invent information or give subjective recommendations.
- Transfer to a human agent happens "if and only if the request cannot be handled within the scope of your actions."
- Orders have four statuses (pending, processed, delivered, cancelled); actions are generally only allowed on pending or delivered orders.
- Modify-items and exchange tools can be called only once per order; modifying items changes the status to 'pending (items modifed)' and blocks further modify or cancel.
- The store has 50 product types, each with variant items; product ids and item ids are unrelated and must not be confused.

---

## Exchange tool: `exchange_delivered_order_items`
Code checks, in order:
- Number of old items must equal number of new items, else "Error: the number of items to be exchanged should match".
- Each new item must exist in the product's variants and be available, else "Error: new item {new_item_id} not found or available".
- Price difference = sum of (new price − old price), rounded to 2 decimals.
- Payment method must exist for the order's user, else "Error: payment method not found".
- If the payment method is a gift card and its balance is below the difference: "Error: insufficient gift card balance to pay for the price difference".
- On success the order is updated: status "exchange requested", `exchange_items` and `exchange_new_items` (sorted), `exchange_payment_method_id`, `exchange_price_difference`; the order is returned as JSON.

Tool description: "Exchange items in a delivered order to new items of the same product type. For a delivered order, return or exchange can be only done once by the agent. The agent needs to explain the exchange detail and ask for explicit user confirmation (yes/no) to proceed."

Parameters (all required): `order_id` (e.g. '#W0000000', note the '#'), `item_ids` (may contain duplicates), `new_item_ids` (same position and same product as the old item), `payment_method_id` (e.g. 'gift_card_0000000' or 'credit_card_0000000', to pay or receive refund of the difference).

## Retail policy: general rules
- Agent can cancel or modify pending orders, return or exchange delivered orders, modify the default user address, or give information about the user's own profile, orders and related products.
- After authentication the agent can provide order, product and profile information (e.g. look up an order id).
- Multiple requests from the same user are fine.
- Must not "make up any information or knowledge or procedures not provided from the user or the tools, or give subjective recommendations or comments."

## Domain basics
- All database times are EST, 24-hour (e.g. "02:30:00" = 2:30 AM EST).
- A profile has email, default address, user id and payment methods; each method is gift card, paypal account or credit card.
- 50 product types; e.g. a 't shirt' has items like 'color blue size M' and 'color red size L'.
- Exchange or modify order tools can only be called once: "Be sure that all items to be changed are collected into a list before making the tool call!!!"

## Cancel pending order
| Rule | Detail |
|---|---|
| Eligibility | Status must be 'pending'; check before acting |
| User confirms | Order id and reason: 'no longer needed' or 'ordered by mistake' |
| Result | Status becomes 'cancelled'; refund to original payment method immediately if gift card, otherwise 5 to 7 business days |

## Modify pending order
- Only for 'pending' orders; check status first. Allowed changes: shipping address, payment method, or product item options, nothing else.

**Modify payment**
- User picks a single payment method different from the original.
- A gift card must have enough balance to cover the total.
- Status stays 'pending'; original method refunded immediately if gift card, else in 5 to 7 business days.

**Modify items**
- Callable once; status becomes 'pending (items modifed)' and the agent can no longer modify or cancel the order. Agent must remind the customer to confirm all items to modify have been provided.
- Each item can change to an available new item of the same product with a different option; no change of product type (shirt to shoe not allowed).
- User must provide a payment method for the price difference; a gift card must cover it.

## Return delivered order
- Status must be 'delivered'; check first.
- User confirms order id, items to return, and a payment method for the refund.
- Refund goes to the original payment method or an existing gift card.
- Status becomes 'return requested'; user receives an email on how to return items.

## Exchange delivered order
- Status must be 'delivered'; agent reminds the customer to confirm all items to exchange were provided.
- Each item exchanges to an available new item of the same product, different option; no product type change.
- User provides a payment method for the price difference; gift card must cover it.
- Status becomes 'exchange requested'; user gets an email on how to return items; no new order is needed.

## Airline policy (start of the next section)
The chunk ends with the opening of the airline policy: current time 2024-05-15 15:00:00 EST; agent helps book, modify or cancel reservations; must list details and get explicit "yes" before booking-database updates (booking, modifying flights, editing baggage, upgrading cabin class, updating passenger information); same rules on no invented information, one tool call at a time, denying requests against policy, and transfer to a human only if out of scope. Domain basics list user profile fields (user id, email, addresses, date of birth, payment methods, reservation numbers, membership tier), reservation fields, and flight statuses ("available" flights can be booked; "delayed"/"on time" and "flying" flights cannot).

**Covers:** Appendix pages 14–18: end of the exchange tool code, full retail agent policy, start of airline agent policy.
