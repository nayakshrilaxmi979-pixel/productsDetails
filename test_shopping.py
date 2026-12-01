from shopping import checkReturn

def test_before():
    assert checkReturn(5) == "product is eligible to return"

def test_today():
    assert checkReturn(7) == "product is eligible to return"

def test_after():
    assert checkReturn(8) == "product is not eligible to return"