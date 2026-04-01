from __future__ import annotations

import copy
import functools
from datetime import datetime


# --- Task 1: Deciding whether functions are pure -----------------------------
#
# Original examples from the assignment:
#
#   balance = 100
#
#   def withdraw(amount):
#       global balance
#       balance -= amount
#       return balance
#
#   def add(a, b):
#       return a + b
#
#   def log_message(msg):
#       print(msg)
#
#   from datetime import datetime
#   def get_hour():
#       return datetime.now().hour
#
# Purity:
# - withdraw: NOT pure. It reads and writes a global variable, so the result
#   depends on hidden state and the function changes the world outside its return value.
# - add: PURE. Same inputs always give the same output; no I/O or globals.
# - log_message: NOT pure. Printing is a side effect; the function interacts with the outside world.
# - get_hour: NOT pure. The result depends on the current clock time, not only on the arguments.


# --- Task 2: Refactor to pure functions (explicit parameters, no globals) ---


def calculate_price(price: float, tax_rate: float) -> float:
    return price * (1 + tax_rate)


# --- Task 3: Functional core / imperative shell ------------------------------


def order_total_with_fee(item_prices: list[float], fee_multiplier: float) -> float:
    subtotal = sum(item_prices)
    return subtotal * fee_multiplier


def process_order(order: dict, fee_multiplier: float = 1.2) -> float:
    print("Processing order...")
    item_prices = order["items"]
    return order_total_with_fee(item_prices, fee_multiplier)


# --- Task 4: forbid mutating the input list ---------------------------------


def add_item(items: list, item) -> list:
    return [*items, item]


# --- Task 5: Immutable update (dict) ----------------------------------------


def update_age(user: dict, new_age: int) -> dict:
    return {**user, "age": new_age}


# --- Task 6: Sorting without mutation -----------------------------------------


def sort_numbers(nums: list[float]) -> list[float]:
    return sorted(nums)


# --- Task 7: Pipeline without mutating the original list ----------------------


def even_squares_pipeline(data: list[int]) -> list[int]:
    return [n * n for n in data if n % 2 == 0]


# --- Task 8: Referential transparency -----------------------------------------
#
# Original examples from the assignment:
#
#   def square(x):
#       return x * x
#
#   import random
#   def random_value():
#       return random.randint(1, 10)
#
#   counter = 0
#   def increment():
#       global counter
#       counter += 1
#       return counter
#
# Referential transparency:
# - square: YES. For a fixed x, `square(x)` can be replaced by its value in expressions.
# - random_value: NO. Different calls can yield different values even with the same (empty) arguments.
# - increment: NO. The result depends on a changing global `counter`.


# --- Task 9: Refactor to referentially transparent time check ---------------


def is_morning(current_hour: int) -> bool:
    return current_hour < 12


def is_morning_now() -> bool:
    return is_morning(datetime.now().hour)


# --- Task 10: Substitution (referential transparency) ------------------------


def double(x: float) -> float:
    return x * 2


# --- Task 11: Pure data pipeline (USD → UAH sum) ------------------------------


def keep_usd(transactions: list[dict]) -> list[dict]:
    return [row for row in transactions if row.get("currency") == "USD"]


def amounts_to_uah(usd_transactions: list[dict], usd_to_uah_rate: float) -> list[float]:
    return [row["amount"] * usd_to_uah_rate for row in usd_transactions]


def sum_amounts(amounts: list[float]) -> float:
    return sum(amounts)


def total_uah_from_usd_transactions(
    transactions: list[dict], usd_to_uah_rate: float
) -> float:
    usd_only = keep_usd(transactions)
    uah_amounts = amounts_to_uah(usd_only, usd_to_uah_rate)
    return sum_amounts(uah_amounts)


# --- Task 12: Functional transformation engine --------------------------------


def pipeline(data, steps: list):
    result = data
    for step in steps:
        result = step(result)
    return result


# --- Task 13: Order processing (pure, referentially transparent) ------------


def items_subtotal(item_prices: list[float]) -> float:
    return sum(item_prices)


def apply_discount(subtotal: float, discount_fraction: float) -> float:
    return subtotal * (1 - discount_fraction)


def apply_tax(amount_before_tax: float, tax_rate: float) -> float:
    return amount_before_tax * (1 + tax_rate)


def compute_order_total(order: dict, tax_rate: float) -> float:
    subtotal = items_subtotal(order["items"])
    after_discount = apply_discount(subtotal, order["discount"])
    return apply_tax(after_discount, tax_rate)


# --- Task 14: Memoization -----------------------------------------------------
#
# Caching is safe only for pure functions: same input → same output.


def slow_function(x: int) -> int:
    if x < 2:
        return x
    return slow_function(x - 1) + slow_function(x - 2)


@functools.lru_cache(maxsize=None)
def memoized_slow_function(x: int) -> int:
    if x < 2:
        return x
    return memoized_slow_function(x - 1) + memoized_slow_function(x - 2)


# --- Task 15: Immutable state history + undo --------------------------------


def push_state(history: tuple, new_state: dict) -> tuple:
    snapshot = {**new_state}
    return history + (snapshot,)


def undo(history: tuple) -> tuple[tuple, dict | None]:
    if len(history) == 0:
        return (), None
    if len(history) == 1:
        return history, history[0]
    new_history = history[:-1]
    return new_history, new_history[-1]


def deep_push_state(history: tuple, new_state: dict) -> tuple:
    snapshot = copy.deepcopy(new_state)
    return history + (snapshot,)



# --- Task 2: Results ----------------------------------------------------------

print("Task 2:", calculate_price(100, 0.2))

# --- Task 3: Results ----------------------------------------------------------

sample_order = {"items": [10.0, 20.0]}
print("Task 3:", process_order(sample_order))

# --- Task 4: Results ----------------------------------------------------------

original_list = [1, 2]
print("Task 4:", add_item(original_list, 3), "original:", original_list)

# --- Task 5: Results ----------------------------------------------------------

user_alice = {"name": "Alice", "age": 25}
older = update_age(user_alice, 26)
print("Task 5:", older, "unchanged:", user_alice)

# --- Task 6: Results ----------------------------------------------------------

nums = [3, 1, 2]
print("Task 6:", sort_numbers(nums), "original:", nums)

# --- Task 7: Results ----------------------------------------------------------

data = [1, 2, 3, 4, 5, 6]
squared_evens = even_squares_pipeline(data)
print("Task 7:", squared_evens, "data unchanged:", data)

# --- Task 9: Results ----------------------------------------------------------

print("Task 9 morning at 9:", is_morning(9))

# --- Task 10: Results ----------------------------------------------------------

five_doubled_sum = double(5) + double(5)
ten_doubled = double(5) * 2
print("Task 10:", five_doubled_sum, "==", ten_doubled)

# --- Task 11: Results ----------------------------------------------------------

transactions = [
    {"amount": 100, "currency": "USD"},
    {"amount": 200, "currency": "EUR"},
    {"amount": 150, "currency": "USD"},
]
rate = 42.0
print("Task 11 total UAH:", total_uah_from_usd_transactions(transactions, rate))

# --- Task 12: Results ----------------------------------------------------------

steps = [
    lambda xs: [n for n in xs if n % 2 == 0],
    lambda xs: [n * n for n in xs],
]
print("Task 12:", pipeline([1, 2, 3, 4, 5, 6], steps))

# --- Task 13: Results ----------------------------------------------------------

order = {"items": [100, 200, 300], "discount": 0.1}
print("Task 13 total:", compute_order_total(order, tax_rate=0.2))

# --- Task 14: Results ----------------------------------------------------------

print("Task 14 memo:", memoized_slow_function(25))

# --- Task 15: Results ----------------------------------------------------------

state0: dict = {"value": 0}
h0: tuple = (state0,)
h1 = push_state(h0, {"value": 1})
h2 = push_state(h1, {"value": 2})
h_after_undo, current = undo(h2)
print("Task 15 after undo current:", current, "history length:", len(h_after_undo))
