# NoSQL

Working with MongoDB: shell scripts that list, insert, query, count, update and delete documents, and Python
functions that do the same through PyMongo.

## MongoDB shell scripts

Run with `cat <file> | mongo` or `cat <file> | mongo my_db`.

| File | Description |
| --- | --- |
| `0-list_databases` | Lists all databases. |
| `1-use_or_create_database` | Switches to `my_db`, created on the first write. |
| `2-insert` | Inserts `{ name: "Holberton school" }` in the `school` collection. |
| `3-all` | Lists all documents in `school`. |
| `4-match` | Lists the documents with `name="Holberton school"`. |
| `5-count` | Displays the number of documents in `school`. |
| `6-update` | Adds `address: "972 Mission street"` to every Holberton school document. |
| `7-delete` | Deletes every document with `name="Holberton school"`. |

## Python files

| File | Description |
| --- | --- |
| `8-all.py` | `list_all(mongo_collection)`: every document, or an empty list. |
| `9-insert_school.py` | `insert_school(mongo_collection, **kwargs)`: inserts a document and returns its `_id`. |
| `10-update_topics.py` | `update_topics(mongo_collection, name, topics)`: replaces the topics of a school. |
| `11-schools_by_topic.py` | `schools_by_topic(mongo_collection, topic)`: the schools that have a topic. |
| `12-log_stats.py` | Prints stats about the Nginx logs in `logs.nginx`. |

## Requirements

- MongoDB 4.4, every shell script starts with a `//` comment
- Python 3.9 with PyMongo 4.8.0, files start with `#!/usr/bin/env python3`
- Code style checked with `pycodestyle`
- Every module and function is documented
