# AccuKnox Django Trainee Assignment

## Part 1: Django Signals

### Question 1: Are Django signals synchronous or asynchronous by default?

**Answer:** Django signals execute synchronously by default.

**Explanation:** The signal receiver executes immediately when the signal is dispatched. The caller waits until the receiver finishes execution.

**Proof:** A `time.sleep(2)` operation inside the signal receiver delays the return of `Student.objects.create()`, demonstrating synchronous execution.

### Question 2: Do Django signals run in the same thread as the caller?

**Answer:** Yes, Django signals execute in the same thread as the caller by default.

**Explanation:** Python's `threading.get_ident()` is used in both the caller and signal receiver. Both return the same thread ID.

### Question 3: Do Django signals run in the same database transaction as the caller?

**Answer:** Yes, when the caller executes inside `transaction.atomic()` using the same database connection.

**Explanation:** Both the Student record and SignalLog record are created within the same transaction. When an exception is raised, both records are rolled back.

Without an explicit atomic transaction, Django uses autocommit by default, so database operations are committed independently.

## Part 2: Custom Classes in Python

### Rectangle Class

Implemented a custom Rectangle class using Python's iterator protocol.

**Requirements fulfilled:**
- Accepts length and width during initialization.
- Supports iteration.
- Returns length first, followed by width.
- Uses `yield` to return values one at a time.

**Expected output:**

```python
{'length': 10}
{'width': 5}
```

## Technologies Used

- Python
- Django
- SQLite
- Python Iterator Protocol