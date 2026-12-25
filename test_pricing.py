from pricing import after_discount, total


def test_total_adds_up_the_cart():
    assert total([150, 50]) == 200


def test_no_discount_keeps_the_price():
    assert after_discount(200, 0) == 200


def test_ten_percent_off():
    assert after_discount(200, 10) == 180
