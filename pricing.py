"""A tiny shop. One function has a bug in it, on purpose."""


def total(prices):
    """Add up everything in the cart."""
    return sum(prices)


def after_discount(price, percent):
    """Take a percentage off the price."""
    return price - price * percent / 100
