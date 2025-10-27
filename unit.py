from academicelement import AcademicElement


class Unit(AcademicElement):
    """Represents a teaching unit containing multiple modules."""

    def __init__(self, name, title, modules):
        super().__init__(name, title)
        self._modules = modules
        self.credit = sum(m.credit for m in self._modules)
        self.coef = sum(m.coef for m in self._modules)

    def add_module(self, module):
        self._modules.append(module)
        self.credit += module.credit
        self.coef += module.coef

    def calculate_average(self):
        """Example of aggregation — combining module averages."""

        if not self._modules:
            return 0


        total = sum(m.calculate_average() * m.coef for m in self._modules)

        coef_sum = sum(m.coef for m in self._modules)

        return total / coef_sum

    def calculate_credits(self):
        """Polymorphism: different modules could override this behavior."""

        if not self._modules:
            return
        avg = self.calculate_average()
        if avg >= 10:
            total_credits = sum(m.credit for m in self._modules)
        else:
            total_credits = sum(m.calculate_credits() for m in self._modules)
        return total_credits