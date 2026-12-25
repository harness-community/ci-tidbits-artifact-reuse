"""Works out what a movie night costs."""

from prices import total_price

FRIENDS = 4

print(f"Movie night for {FRIENDS} friends")
print(f"Total price: {total_price(FRIENDS):.2f}")
