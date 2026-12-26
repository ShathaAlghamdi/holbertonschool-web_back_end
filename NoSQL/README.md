# NoSQL

Introduction to MongoDB with the `mongo` shell (4.4) and PyMongo (4.8.0).

| File | Description |
| --- | --- |
| `0-list_databases` | Lists all databases |
| `1-use_or_create_database` | Creates or uses the database `my_db` |
| `2-insert` | Inserts a document in the collection `school` |
| `3-all` | Lists all documents in `school` |
| `4-match` | Lists documents with `name="Holberton school"` |
| `5-count` | Displays the number of documents in `school` |
| `6-update` | Adds an `address` to the matching documents |
| `7-delete` | Deletes the matching documents |
| `8-all.py` | `list_all(mongo_collection)` |
| `9-insert_school.py` | `insert_school(mongo_collection, **kwargs)` |
| `10-update_topics.py` | `update_topics(mongo_collection, name, topics)` |
| `11-schools_by_topic.py` | `schools_by_topic(mongo_collection, topic)` |
| `12-log_stats.py` | Prints stats about the Nginx logs in `logs.nginx` |

## Usage

```
cat 0-list_databases | mongo
cat 2-insert | mongo my_db
./12-log_stats.py
```
