from cart import total

def test_total_without_discount():
    assert total([100, 200]) == 300

def test_empty_cart():
    assert total([]) == 0
