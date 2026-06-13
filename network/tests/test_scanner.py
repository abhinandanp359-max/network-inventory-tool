from scanner import check_host

def test_check_host():
    result = check_host("localhost")
    assert "host" in result
    assert "reachable" in result