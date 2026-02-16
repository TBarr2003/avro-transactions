from fastavro import reader

# Open the Avro file
with open("transactions_v1.avro", "rb") as f:
    avro_reader = reader(f)

    # Print header row (to match CSV)
    print("id,event_time,user_email,amount")

    # Print each record as CSV format
    for record in avro_reader:
        print(
            f"{record['id']},{record['event_time']},{record['user_email']},{record['amount']}")
