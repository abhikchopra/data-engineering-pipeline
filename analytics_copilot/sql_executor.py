from google.cloud import bigquery

client = bigquery.Client()


def run_query(sql):

    query_job = client.query(sql)

    results = query_job.result()

    rows = []

    for row in results:
        rows.append(dict(row))

    return rows