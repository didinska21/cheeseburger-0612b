import os

TEXT = "Steam bun; sear thin 45g 80/20 patty 75s/side at 400°F, salt+pepper; American cheese, 2 pickles, 1 tsp rehydrated onion, 5 dots mustard+ketchup; foil-wrap 60s."

assert len(TEXT) <= 160, len(TEXT)
assert "\n" not in TEXT

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(len(TEXT))
