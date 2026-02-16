import json

import pandas as pd
from fastavro import parse_schema, writer

# Load CSV
df = pd.read_csv("data/transactions_v1.csv")

# Load Avro schema
with open("schemas/transactions_v1.avsc", "r") as f:
    schema = json.load(f)

parsed_schema = parse_schema(schema)

# Convert dataframe rows to dict records
records = df.to_dict(orient="records")

# Write Avro file
with open("transactions_v1.avro", "wb") as out:
    writer(out, parsed_schema, records)

print("Avro file created successfully!")
