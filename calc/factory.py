from calc import shapes

KINDS = {"a": "A", "b": "B"}


def make(kind):
    return getattr(shapes, KINDS[kind])()
