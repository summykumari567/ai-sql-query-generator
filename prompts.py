def create_prompt(query, database):

    return f"""
    Convert the following
    natural language request
    into a valid SQL query.

    Database:
    {database}

    User Request:
    {query}

    Return only SQL query.
    """