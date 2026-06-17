def validate_sql(sql):

    keywords = [
        "SELECT",
        "INSERT",
        "UPDATE",
        "DELETE"
    ]

    for keyword in keywords:
        if keyword in sql.upper():
            return True

    return False