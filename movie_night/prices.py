TICKET = 12
POPCORN = 7


def total_price(friends):
    """One ticket each, and one popcorn for every two friends."""
    popcorns = (friends + 1) // 2
    return friends * TICKET + popcorns * POPCORN
