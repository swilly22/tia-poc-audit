from calc.factory import make


def test_a_run():
    assert make("a").run() == 2
