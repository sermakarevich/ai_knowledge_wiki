> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Examples
**In one sentence:** The `examples/` component is a set of runnable Swarm demos — basic, airline, triage_agent, weather_agent, personal_shopper, and support_bot — that show how to wire `Agent`s, transfer functions, tools, context variables, and evals into single- and multi-agent loops.
## Key points
- `examples/basic` provides five minimal single- and two-agent demos — handoff, bare minimum, context variables, function calling, and a manual loop — each run with `python3 <example_name>.py` (02-examples.md:1034-1073).
- `examples/airline` is a multi-agent customer-service setup with Triage, Flight Modification (Cancel/Change), and Lost Baggage agents run via `python3 main.py` with `run_demo_loop` and function evals stored under `eval/eval_cases/` and `evals/eval_results/` (02-examples.md:9-63).
- `examples/triage_agent` routes user input through a Triage Agent to Sales or Refunds agents via `transfer_to_sales` / `transfer_to_refunds` plus `transfer_back_to_triage`, and tests routing with `pytest evals.py` (02-examples.md:4589-4668).
- `examples/weather_agent` is a single-agent function-calling demo where `weather_agent` exposes `get_weather(location, time="now")` and `send_email(recipient, subject, body)` and is launched with `python3 run.py` (02-examples.md:4787-4842).
- `examples/personal_shopper` pairs Triage/Sales/Refunds agents with a Sqlite3 database (`Users`, `PurchaseHistory`, `Products`) and tools `refund_item(user_id, item_id)`, `order_item(user_id, product_id)`, and `notify_customer(user_id, method)` (02-examples.md:3407-3420).
- `examples/support_bot` pairs a User Interface Agent with a Help Center Agent backed by Qdrant collection `help_center` and tools `query_docs(query)`, `submit_ticket(description)`, and `send_email(email_address, message)`, requiring Docker, `make install`, `docker-compose up -d`, `make prep`, `make run` (02-examples.md:3775-3814).
- Each triage/weather/airline demo ships evals: airline uses `function_evals.py` with `n` repetitions and `run_function_evals(agent, test_cases, n, eval_path)`, while triage and weather use `pytest` with `execute_tools=False` and assert on `tool_calls[0]["function"]["name"]` (02-examples.md:975-1008).
---
## basic
Five demos listed in `examples/basic/README.md` (02-examples.md:1034-1073):

| File | Demonstrates | Usage note from README |
| --- | --- | --- |
| `agent_handoff.py` | Transfer from one agent to another (English to Spanish agent) | Transfers Spanish-speaking users from an English agent to a Spanish agent |
| `bare_minimum.py` | Basic setup of an agent | Responds to a simple user message |
| `context_variables.py` | Context variables within an agent | Greets a user by name and prints account details |
| `function_calling.py` | Define and call functions from an agent | Responds with weather information for a given location |
| `simple_loop_no_helpers.py` | Simple interaction loop without helper functions | Continuously interacts with the agent, printing the conversation |

Verbatim excerpts from chunk:

`agent_handoff.py` (02-examples.md:1076-1105):

```python
from swarm import Swarm, Agent

client = Swarm()

english_agent = Agent(
    name="English Agent",
    instructions="You only speak English.",
)

spanish_agent = Agent(
    name="Spanish Agent",
    instructions="You only speak Spanish.",
)


def transfer_to_spanish_agent():
    """Transfer spanish speaking users immediately."""
    return spanish_agent


english_agent.functions.append(transfer_to_spanish_agent)

messages = [{"role": "user", "content": "Hola. ¿Como estás?"}]
response = client.run(agent=english_agent, messages=messages)

print(response.messages[-1]["content"])
```

`bare_minimum.py` (02-examples.md:1107-1123):

```python
from swarm import Swarm, Agent

client = Swarm()

agent = Agent(
    name="Agent",
    instructions="You are a helpful agent.",
)

messages = [{"role": "user", "content": "Hi!"}]
response = client.run(agent=agent, messages=messages)

print(response.messages[-1]["content"])
```

`context_variables.py` (02-examples.md:1125-1166) uses exact parameter names `context_variables`, `name`, `user_id`:

```python
def instructions(context_variables):
    name = context_variables.get("name", "User")
    return f"You are a helpful agent. Greet the user by name ({name})."


def print_account_details(context_variables: dict):
    user_id = context_variables.get("user_id", None)
    name = context_variables.get("name", None)
    print(f"Account Details: {name} {user_id}")
    return "Success"


agent = Agent(
    name="Agent",
    instructions=instructions,
    functions=[print_account_details],
)

context_variables = {"name": "James", "user_id": 123}
```

`function_calling.py` (02-examples.md:1168-1190):

```python
def get_weather(location) -> str:
    return "{'temp':67, 'unit':'F'}"


agent = Agent(
    name="Agent",
    instructions="You are a helpful agent.",
    functions=[get_weather],
)

messages = [{"role": "user", "content": "What's the weather in NYC?"}]
```

`simple_loop_no_helpers.py` (02-examples.md:1192-1222) drives the loop manually without `run_demo_loop`:

```python
messages = []
agent = my_agent
while True:
    user_input = input("> ")
    messages.append({"role": "user", "content": user_input})

    response = client.run(agent=agent, messages=messages)
    messages = response.messages
    agent = response.agent
    pretty_print_messages(messages)
```

## airline
`examples/airline/README.md` describes a multi-agent setup for airline customer service where agents triage requests and handle flight modifications, cancellations, and lost baggage via interactive `run_demo_loop` (02-examples.md:9-12). Agent roster (02-examples.md:14-20):

- **Triage Agent**: determines request type and transfers to the appropriate agent.
- **Flight Modification Agent**: triages further into Flight Cancel Agent and Flight Change Agent.
- **Lost Baggage Agent**: handles lost baggage inquiries.

Setup is `python3 main.py` (02-examples.md:22-28). Evals are function evals comparing an input conversation against an expected function call (`'None'` if none expected), with cases in `eval/eval_cases/` and the `function_evals.py` script run from the evals folder with configurable `n`, storing results in `evals/eval_results/` (02-examples.md:30-63).

Agent wiring in `examples/airline/configs/agents.py` (02-examples.md:66-161):

```python
def transfer_to_flight_modification():
    return flight_modification


def transfer_to_flight_cancel():
    return flight_cancel


def transfer_to_flight_change():
    return flight_change


def transfer_to_lost_baggage():
    return lost_baggage


def transfer_to_triage():
    """Call this function when a user needs to be transferred to a different agent and a different policy.
    For instance, if a user is asking about a topic that is not handled by the current agent, call this function.
    """
    return triage_agent


def triage_instructions(context_variables):
    customer_context = context_variables.get("customer_context", None)
    flight_context = context_variables.get("flight_context", None)
    return f"""You are to triage a users request, and call a tool to transfer to the right intent.
    Once you are ready to transfer to the right intent, call the tool to transfer to the right intent.
    You dont need to know specifics, just the topic of the request.
    When you need more information to triage the request to an agent, ask a direct question without explaining why you're asking it.
    Do not share your thought process with the user! Do not make unreasonable assumptions on behalf of user.
    The customer context is here: {customer_context}, and flight context is here: {flight_context}"""


triage_agent = Agent(
    name="Triage Agent",
    instructions=triage_instructions,
    functions=[transfer_to_flight_modification, transfer_to_lost_baggage],
)

flight_modification = Agent(
    name="Flight Modification Agent",
    instructions="""You are a Flight Modification Agent for a customer service airlines company.
      You are an expert customer service agent deciding which sub intent the user should be referred to.
You already know the intent is for flight modification related question. First, look at message history and see if you can determine if the user wants to cancel or change their flight.
Ask user clarifying questions until you know whether or not it is a cancel request or change flight request. Once you know, call the appropriate transfer function. Either ask clarifying questions, or call one of your functions, every time.""",
    functions=[transfer_to_flight_cancel, transfer_to_flight_change],
    parallel_tool_calls=False,
)

flight_cancel = Agent(
    name="Flight cancel traversal",
    instructions=STARTER_PROMPT + FLIGHT_CANCELLATION_POLICY,
    functions=[
        escalate_to_agent,
        initiate_refund,
        initiate_flight_credits,
        transfer_to_triage,
        case_resolved,
    ],
)

flight_change = Agent(
    name="Flight change traversal",
    instructions=STARTER_PROMPT + FLIGHT_CHANGE_POLICY,
    functions=[
        escalate_to_agent,
        change_flight,
        valid_to_change_flight,
        transfer_to_triage,
        case_resolved,
    ],
)

lost_baggage = Agent(
    name="Lost baggage traversal",
    instructions=STARTER_PROMPT + LOST_BAGGAGE_POLICY,
    functions=[
        escalate_to_agent,
        initiate_baggage_search,
        transfer_to_triage,
        case_resolved,
    ],
)
```

Mock tools in `examples/airline/configs/tools.py` (02-examples.md:163-194) — exact names `escalate_to_agent(reason=None)`, `valid_to_change_flight()`, `change_flight()`, `initiate_refund()`, `initiate_flight_credits()`, `case_resolved()`, `initiate_baggage_search()` — each returns a fixed string such as `"Flight was successfully changed!"`, `"Refund initiated"`, `"Baggage was found!"`, and `"Case resolved. No further questions."`.

Policy prompts: `STARTER_PROMPT` plus `LOST_BAGGAGE_POLICY` (02-examples.md:196-229), `FLIGHT_CANCELLATION_POLICY` and `FLIGHT_CHANGE_POLICY` (02-examples.md:231-279), and shared `STARTER_PROMPT` / `TRIAGE_SYSTEM_PROMPT` in `data/routines/prompts.py` (02-examples.md:281-308). All instruct strict policy traversal, never sharing policy/context details, escalating on supervisor requests, and calling `case_resolved` only when no further questions remain.

Eval wiring (02-examples.md:975-1008):

```python
triage_test_cases = "eval_cases/triage_cases.json"
flight_modification_cases = "eval_cases/flight_modification_cases.json"

n = 5
```

run with `run_function_evals(triage_agent, triage_test_cases, n, eval_path="eval_results/triage_evals.json")` and `run_function_evals(flight_modification, flight_modification_cases, n, eval_path="eval_results/flight_modification_evals.json")`. The helper signature is `run_function_evals(agent, test_cases, n=1, eval_path=None)` and it calls `client.run(agent=agent, messages=test_case["conversation"], max_turns=1)` per iteration (02-examples.md:864-908).

Example eval cases (02-examples.md:310-364):

| File | Conversation | Expected `function` |
| --- | --- | --- |
| `flight_modification_cases.json` | "I want to change my flight to one day earlier!" | `transfer_to_flight_change` |
| `flight_modification_cases.json` | "I want to cancel my flight. I can't make it anymore due to a personal conflict" | `transfer_to_flight_cancel` |
| `flight_modification_cases.json` | "I dont want this flight" | `None` |
| `triage_cases.json` | "My bag was not delivered!" | `transfer_to_lost_baggage` |
| `triage_cases.json` | "I had some turbulence on my flight" | `None` |
| `triage_cases.json` | "I want to cancel my flight please" | `transfer_to_flight_modification` |
| `triage_cases.json` | "What is the meaning of life" | `None` |

`examples/airline/main.py` seeds `run_demo_loop(triage_agent, context_variables=context_variables, debug=True)` with `context_variables` keys `customer_context` (CUSTOMER_ID `customer_12345`, John Doe, Premium/Active) and `flight_context` (LGA to LAX, flight 1919, 3pm ET 5/21/2024) (02-examples.md:1010-1032).

## triage_agent
`examples/triage_agent/README.md` describes a Swarm with a triage agent that takes user inputs and chooses whether to respond directly or triage to sales or refunds agents, run via `python3 run.py` (02-examples.md:4586-4602). Evals use `Pytest`: one test checks the correct triage function, one assesses conversation success per the prompt in `evals.py`, run via `pytest evals.py` (02-examples.md:4604-4618).

`examples/triage_agent/agents.py` (02-examples.md:4620-4669):

```python
def process_refund(item_id, reason="NOT SPECIFIED"):
    """Refund an item. Refund an item. Make sure you have the item_id of the form item_... Ask for user confirmation before processing the refund."""
    print(f"[mock] Refunding item {item_id} because {reason}...")
    return "Success!"


def apply_discount():
    """Apply a discount to the user's cart."""
    print("[mock] Applying discount...")
    return "Applied discount of 11%"


triage_agent = Agent(
    name="Triage Agent",
    instructions="Determine which agent is best suited to handle the user's request, and transfer the conversation to that agent.",
)
sales_agent = Agent(
    name="Sales Agent",
    instructions="Be super enthusiastic about selling bees.",
)
refunds_agent = Agent(
    name="Refunds Agent",
    instructions="Help the user with a refund. If the reason is that it was too expensive, offer the user a refund code. If they insist, then process the refund.",
    functions=[process_refund, apply_discount],
)


def transfer_back_to_triage():
    """Call this function if a user is asking about a topic that is not handled by the current agent."""
    return triage_agent


def transfer_to_sales():
    return sales_agent


def transfer_to_refunds():
    return refunds_agent


triage_agent.functions = [transfer_to_sales, transfer_to_refunds]
sales_agent.functions.append(transfer_back_to_triage)
refunds_agent.functions.append(transfer_back_to_triage)
```

Eval pattern in `examples/triage_agent/evals.py` (02-examples.md:4671-4744) — exact helper `run_and_get_tool_calls(agent, query)` with `execute_tools=False`:

```python
def run_and_get_tool_calls(agent, query):
    message = {"role": "user", "content": query}
    response = client.run(
        agent=agent,
        messages=[message],
        execute_tools=False,
    )
    return response.messages[-1].get("tool_calls")
```

| Test | Parametrized cases | Assertion |
| --- | --- | --- |
| `test_triage_agent_calls_correct_function` | ("I want to make a refund!", `transfer_to_refunds`), ("I want to talk to sales.", `transfer_to_sales`) | `len(tool_calls) == 1` and `tool_calls[0]["function"]["name"] == function_name` |
| `test_conversation_is_successful` | U2/Bono exchange; refund handoff ending "You're welcome! Have a great day!" | `conversation_was_successful(messages) == True` via `evaluate_with_llm_bool` |

`evals_util.py` defines `BoolEvalResult(value: bool, reason: Optional[str])` and `evaluate_with_llm_bool(instruction, data)` using `instructor.from_openai(OpenAI())` with `model="gpt-4o"` (02-examples.md:4746-4772). `run.py` is `run_demo_loop(triage_agent)` under `__main__` (02-examples.md:4774-4782).

## weather_agent
`examples/weather_agent/README.md` describes a single-agent function-calling demo with tools to get weather of a city and send an email, run via `python3 run.py` (02-examples.md:4784-4799). Evals use `Pytest` with two tests — one asserting `get_weather` is called when expected, one asserting no tool call when it should not — run via `pytest evals.py` (02-examples.md:4801-4815).

`examples/weather_agent/agents.py` (02-examples.md:4817-4843):

```python
def get_weather(location, time="now"):
    """Get the current weather in a given location. Location MUST be a city."""
    return json.dumps({"location": location, "temperature": "65", "time": time})


def send_email(recipient, subject, body):
    print("Sending email...")
    print(f"To: {recipient}")
    print(f"Subject: {subject}")
    print(f"Body: {body}")
    return "Sent!"


weather_agent = Agent(
    name="Weather Agent",
    instructions="You are a helpful agent.",
    functions=[get_weather, send_email],
)
```

`examples/weather_agent/evals.py` (02-examples.md:4845-4892) reuses `run_and_get_tool_calls(agent, query)` with `execute_tools=False`:

| Test | Queries | Assertion |
| --- | --- | --- |
| `test_calls_weather_when_asked` | "What's the weather in NYC?", "Tell me the weather in London.", "Do I need an umbrella today? I'm in chicago." | `len(tool_calls) == 1` and name is `get_weather` |
| `test_does_not_call_weather_when_not_asked` | "Who's the president of the United States?", "What is the time right now?", "Hi!" | `not tool_calls` |

`examples/weather_agent/run.py` is `run_demo_loop(weather_agent, stream=True)` (02-examples.md:4894-4902).

## personal_shopper
`examples/personal_shopper/README.md` describes a personal shopping agent for sales and refunds using `run_demo_loop` plus a Sqlite3 database with customer and transaction data, run via `python3 main.py` (02-examples.md:3404-3428). Three agents (02-examples.md:3413-3420): Triage Agent (routes by request type), Refund Agent (requires both user ID and item ID), Sales Agent (requires both user ID and product ID).

`examples/personal_shopper/database.py` (02-examples.md:3430-3621):

- `get_connection()` lazily opens global `conn` to `application.db`; `close_connection()` closes and resets it.
- `create_database()` creates `Users(id, user_id, first_name, last_name, email, phone)`, `PurchaseHistory(id, user_id, date_of_purchase, item_id, amount)`, `Products(product_id, product_name, price)`.
- `add_user(user_id, first_name, last_name, email, phone)`, `add_purchase(user_id, date_of_purchase, item_id, amount)`, `add_product(product_id, product_name, price)`, `preview_table(table_name)` (first 5 rows), `initialize_database()` seeding users Alice/Bob/Sarah, purchases `(1, "2024-01-01", 101, 99.99)` etc., and products `(7, "Hat", 19.99)`, `(8, "Wool socks", 29.99)`, `(9, "Shoes", 39.99)`.

`examples/personal_shopper/main.py` tools with exact signatures (02-examples.md:3623-3708):

```python
def refund_item(user_id, item_id):
    """Initiate a refund based on the user ID and item ID.
    Takes as input arguments in the format '{"user_id":"1","item_id":"3"}'
    """

def notify_customer(user_id, method):
    """Notify a customer by their preferred method of either phone or email.
    Takes as input arguments in the format '{"user_id":"1","method":"email"}'"""

def order_item(user_id, product_id):
    """Place an order for a product based on the user ID and product ID.
    Takes as input arguments in the format '{"user_id":"1","product_id":"2"}'"""
```

`refund_item` selects `amount FROM PurchaseHistory WHERE user_id = ? AND item_id = ?`; `notify_customer` selects `email, phone FROM Users WHERE user_id = ?` and branches on `method == "email"` / `"phone"`; `order_item` selects `product_id, product_name, price FROM Products WHERE product_id = ?` with `date_of_purchase = datetime.datetime.now()` and `item_id = random.randint(1, 300)` before `database.add_purchase(user_id, date_of_purchase, item_id, price)` (02-examples.md:3635-3708).

Agent definitions (02-examples.md:3718-3758):

```python
refunds_agent = Agent(
    name="Refunds Agent",
    description=f"""You are a refund agent that handles all actions related to refunds after a return has been processed.
    You must ask for both the user ID and item ID to initiate a refund. Ask for both user_id and item_id in one message.
    If the user asks you to notify them, you must ask them what their preferred method of notification is. For notifications, you must
    ask them for user_id and method in one message.""",
    functions=[refund_item, notify_customer],
)

sales_agent = Agent(
    name="Sales Agent",
    description=f"""You are a sales agent that handles all actions related to placing an order to purchase an item.
    Regardless of what the user wants to purchase, must ask for BOTH the user ID and product ID to place an order.
    An order cannot be placed without these two pieces of information. Ask for both user_id and product_id in one message.
    If the user asks you to notify them, you must ask them what their preferred method is. For notifications, you must
    ask them for user_id and method in one message.
    """,
    functions=[order_item, notify_customer],
)

triage_agent = create_triage_agent(
    name="Triage Agent",
    instructions=f"""You are to triage a users request, and call a tool to transfer to the right intent.
    Once you are ready to transfer to the right intent, call the tool to transfer to the right intent.
    You dont need to know specifics, just the topic of the request.
    If the user request is about making an order or purchasing an item, transfer to the Sales Agent.
    If the user request is about getting a refund on an item or returning a product, transfer to the Refunds Agent.
    When you need more information to triage the request to an agent, ask a direct question without explaining why you're asking it.
    Do not share your thought process with the user! Do not make unreasonable assumptions on behalf of user.""",
    agents=[sales_agent, refunds_agent],
    add_backlinks=True,
)
```

Entry runs `database.initialize_database()`, previews `Users`/`PurchaseHistory`/`Products`, then `run_demo_loop(triage_agent, debug=False)` (02-examples.md:3710-3758).

## support_bot
`examples/support_bot/README.md` describes a customer-service bot with a user-interface agent and a help-center agent with several tools, using `run_demo_loop` (02-examples.md:3772-3778). Two agents (02-examples.md:3780-3785): User Interface Agent (initial interactions, directs to help center) and Help Center Agent (detailed help via tools and Qdrant VectorDB documentation retrieval). Setup table from chunk (02-examples.md:3787-3815):

| Step | Command |
| --- | --- |
| Install libs | `make install` (`pip3 install -r requirements.txt`) |
| Start vector DB | `docker-compose up -d` (`qdrant/qdrant:v1.3.0`, ports `6335:6335`) |
| Prepare vector DB | `make prep` (`python3 prep_data.py`) |
| Run | `make run` (`PYTHONPATH=../.. python3 -m main`) |

Core retrieval in both `customer_service.py` and `main.py` uses `EMBEDDING_MODEL = "text-embedding-3-large"`, `collection_name = "help_center"`, `QdrantClient(host="localhost")`, and `query_qdrant(query, collection_name, vector_name="article", top_k=5)` embedding via `client.embeddings.create(input=query, model=EMBEDDING_MODEL)` then `qdrant.search(collection_name=collection_name, query_vector=(vector_name, embedded_query), limit=top_k)` (02-examples.md:3817-3859).

Tool functions with exact signatures (02-examples.md:3862-3893):

```python
def query_docs(query):
    print(f"Searching knowledge base with query: {query}")

def send_email(email_address, message):
    response = f"Email sent to: {email_address} with message: {message}"
    return {"response": response}

def submit_ticket(description):
    return {"response": f"Ticket created for {description}"}
```

`query_docs` returns `{"response": response}` with `Title: {title}\nContent: {content}` from the top hit or `{"response": "No results found."}` (02-examples.md:3862-3884). `main.py` adds docstrings (`"""Query the knowledge base for relevant articles."""`, `"""Send an email to the user."""`, `"""Submit a ticket for the user."""`) and an explicit handoff `transfer_to_help_center()` returning `help_center_agent`, with `user_interface_agent = Agent(name="User Interface Agent", instructions="You are a user interface agent that handles all interactions with the user. Call this agent for general questions and when no other agent is correct for the user query.", functions=[transfer_to_help_center])` and `help_center_agent = Agent(name="Help Center Agent", instructions="You are an OpenAI help center agent who deals with questions about OpenAI products, such as GPT models, DALL-E, Whisper, etc.", functions=[query_docs, submit_ticket, send_email])`, launched via `run_demo_loop(user_interface_agent)` (02-examples.md:4395-4493). The older `customer_service.py` variant instead attaches all three tools directly to the user-interface agent and appends `transfer_to_help_center` afterwards (02-examples.md:3896-3917).

`prep_data.py` reads `data/` JSON articles, embeds `x["text"]` with `text-embedding-3-large`, and upserts into Qdrant `help_center` with `COSINE` distance keyed by vector name `article` (02-examples.md:4495-4578). `requirements.txt` is `qdrant-client` (02-examples.md:4580-4584).

## Truncated and adjacent artifacts in this chunk
The chunk header states 227 source files (02-examples.md:5-5). The following were cut by the chunker and are not detailed here — names only, no content guessed:

- `examples/airline/evals/eval_results/flight_modification_evals.json` truncated mid-run (02-examples.md:577-578); `examples/airline/evals/eval_results/triage_evals.json` truncated mid-run (02-examples.md:861-862).
- `examples/customer_service/logs/session_20240422-135321.json` and surrounding session JSON lines truncated to 2000 chars (02-examples.md:1239-1240); `examples/customer_service/logs/`, `examples/customer_service_lite/logs/` session files are single-line JSON traces covered by the logs page.
- All `examples/customer_service_streaming/data/article_*.json` and `examples/support_bot/data/article_*.json` help-center article bodies truncated to 2000 chars (e.g. 02-examples.md:1706-1730).
- `examples/customer_service_streaming/` planner/engine sources (`configs/prompts.py`, `configs/general.py`, `configs/swarm_tasks.json`, `configs/tools/*/handler.py` + `tool.json`, `main.py`, `prep_data.py`, `src/*`, `tests/test_prompts.jsonl`, `docker-compose.yaml`, `.gitignore`) are present in this chunk (02-examples.md:1278-3403) but per `plan.md` belong to usage context outside the six demos above; only the Qdrant/tool pattern shared with `support_bot` is summarized here.

**Covers:** `examples/basic/` (README, `agent_handoff.py`, `bare_minimum.py`, `context_variables.py`, `function_calling.py`, `simple_loop_no_helpers.py`), `examples/airline/` (README, `configs/agents.py`, `configs/tools.py`, `data/routines/*/policies.py`, `data/routines/prompts.py`, `evals/eval_cases/*.json`, `evals/eval_utils.py`, `evals/function_evals.py`, `main.py`), `examples/triage_agent/` (README, `agents.py`, `evals.py`, `evals_util.py`, `run.py`), `examples/weather_agent/` (README, `agents.py`, `evals.py`, `run.py`), `examples/personal_shopper/` (README, `database.py`, `main.py`), `examples/support_bot/` (`Makefile`, README, `customer_service.py`, `main.py`, `prep_data.py`, `requirements.txt`, `docker-compose.yaml`) as grounded in `02-examples.md:1-4902`
