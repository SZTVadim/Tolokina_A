def find_log_entries(log_type: str):
    with open(r"C:\Users\user\Documents\Tolokina_A\data_test\application.log", "r") as log_file:
        for line in log_file:
            if log_type in line:
                print(line.strip())


find_log_entries("ERROR")


def service_tickets(total: int):
    for number in range(1, total + 1):
        yield f"Талон №{number}"


tickets = service_tickets(3)

print(next(tickets))

for ticket in tickets:
    print(ticket)
