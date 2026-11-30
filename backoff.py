backoff = 10
for count in range(1,9):
    print(f"count: {count}, backoff (seconds): {backoff}")
    backoff *= 2
    if backoff > 300:
        backoff = 300
