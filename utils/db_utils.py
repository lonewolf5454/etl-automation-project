import psycopg2

def get_connection():
    return psycopg2.connect(
        host="localhost",
        database="etl_db",
        user="admin",
        password="admin",
        port="5432"
    )


def get_single_value(query):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(query)
    result = cur.fetchone()[0]

    cur.close()
    conn.close()

    return result


def get_rows(query):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(query)
    result = cur.fetchall()

    cur.close()
    conn.close()

    return result

def get_schema(table_name):
    schema, table = table_name.split(".")

    query = f"""
        select column_name, data_type
        from information_schema.columns
        where table_schema = '{schema}' and table_name = '{table}'
        order by ordinal_position;
    """

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(query)
    result = cur.fetchall()

    cur.close()
    conn.close()

    return result