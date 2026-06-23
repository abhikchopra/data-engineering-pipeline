def validate_sql(sql):

    sql_lower = sql.lower()

    blocked_words = [
        "drop",
        "delete",
        "truncate",
        "update",
        "insert",
        "alter"
    ]

    for word in blocked_words:

        if word in sql_lower:
            return False

    return True