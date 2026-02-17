import json

import pandas as pd
from fastavro import parse_schema, writer

# Load CSV
df = pd.read_csv("data/transactions_v2.csv")

# Load new schema
with open("schemas/transactions_v2.avsc", "r") as f:
    schema = json.load(f)

parsed_schema = parse_schema(schema)

records = df.to_dict(orient="records")

# Write NEW Avro file (different name!)
with open("transactions_v2.avro", "wb") as out:
    writer(out, parsed_schema, records)

print("Avro v2 file created successfully!")
