from backend.privacy import mask_aadhaar, mask_for_display, mentions_secret


def test_mask_aadhaar_variants():
    assert mask_aadhaar("1234-5678-9012") == "XXXX XXXX 9012"
    assert mask_aadhaar("123456789012") == "XXXX XXXX 9012"
    assert mask_aadhaar("a 1111 2222 3333 b 4444 5555 6666") == "a XXXX XXXX 3333 b XXXX XXXX 6666"


def test_mask_aadhaar_leaves_other_numbers_alone():
    assert mask_aadhaar("pension 1500 rupees") == "pension 1500 rupees"
    assert mask_aadhaar("1234567890123") == "1234567890123"  # 13 digits: not an Aadhaar


def test_mentions_secret():
    assert mentions_secret("my OTP is 4321")
    assert mentions_secret("मेरा ओटीपी बताओ")
    assert mentions_secret("password")
    assert not mentions_secret("my name is Ramesh")
    assert not mentions_secret("pinned")  # whole words only


def test_mask_for_display():
    assert mask_for_display({"sensitive": True}, "9012") == "XXXX XXXX 9012"
    assert mask_for_display({}, 42) == "42"
