# Session 30: PostgreSQL & Performance

Short task answers and a practical challenge. Code examples are in the [`examples/`](examples) folder.

## 1. Two differences between SQLite and PostgreSQL

| | SQLite | PostgreSQL |
|---|---|---|
| **Architecture** | File-based and embedded. The database is a single file inside the app, with no separate server. | Client-server. Runs as its own server process that the app connects to. |
| **Concurrency** | Limited. Only one writer at a time. | Handles many simultaneous users and writes well (MVCC), so it suits production. |

PostgreSQL also offers more advanced features (JSONB, full-text search, richer data types, user permissions), while SQLite needs zero setup, which is why Django uses it by default in development.

## 2. Purpose of a database index

An index is a data structure (usually a B-tree) that lets the database find rows quickly without scanning the whole table, like the index at the back of a book.

- **Benefit:** faster `SELECT` queries, filters, and joins on indexed columns.
- **Trade-off:** slightly slower writes and extra storage, since the index is updated on every insert or update.

See [`examples/models_index_example.py`](examples/models_index_example.py).

## 3. What `transaction.atomic()` does

It wraps a block of database operations in a single transaction. Either all operations succeed and are committed, or if any error occurs, all are rolled back and nothing is saved. This keeps data consistent (for example, a bank transfer must both deduct and add money, or do neither).

See [`examples/atomic_example.py`](examples/atomic_example.py).

## 4. `bulk_create()` example: three tasks

```python
Task.objects.bulk_create([
    Task(title="Write report", description="Finish weekly report"),
    Task(title="Review code", description="Review pull requests"),
    Task(title="Send emails", description="Reply to pending emails"),
])
```

This inserts all three rows in one database query instead of three separate `.save()` calls. Note: it does not call each model's `save()` method or send `post_save` signals.

Full example: [`examples/bulk_create_example.py`](examples/bulk_create_example.py).

## 5. Two tasks that should run in the background

1. **Sending emails** (welcome emails, password resets, notifications). The user should not wait for the mail server.
2. **Generating reports or exporting large files** (PDF, CSV, Excel). These take time and would freeze the page.

These are typically handled with a task queue such as Celery with Redis or RabbitMQ.

## Practical Challenge: How caching makes a Django dashboard faster

A dashboard usually runs heavy queries (counts, sums, aggregations) on every page load. If 100 users open it, the same expensive queries run 100 times even though the data barely changed.

Caching stores the result of an expensive computation in fast memory (Redis or Memcached) so later requests can read it instantly:

1. First request: check cache, find it empty, run the queries, store the result.
2. Next requests: find the result in cache and return it with no database work.
3. After a timeout (e.g. 5 minutes), or when the data changes, the cache is refreshed.

**Result:** fewer database queries, lower server load, and a faster dashboard. The trade-off is that data can be slightly stale until the cache expires, so timeouts or invalidation should match how fresh the data needs to be.

See [`examples/caching_dashboard_example.py`](examples/caching_dashboard_example.py).
