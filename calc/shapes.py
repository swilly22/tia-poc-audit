from calc.core import scale


class A:
    def run(self):
        return scale(1)


class B:
    def run(self):
        return 0


class C:
    def run(self):
        from calc.core import halve
        return halve(4)
