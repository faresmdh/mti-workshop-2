from academicelement import AcademicElement


class Semester(AcademicElement):
    def __init__(self, name, title, units=[]):
        super().__init__(name, title)
        self._units = units

    def add_unit(self, unit):
        self._units.append(unit)

    def calculate_average(self):
        """Example of aggregation — combining module averages."""
        if not self._units:
            return 0

        total = sum(u.calculate_average() * u.coef for u in self._units)
        coef_sum = sum(u.coef for u in self._units)
        return total / coef_sum

    def calculate_credits(self):
        """Polymorphism: different modules could override this behavior."""
        if not self._units:
            return 0
        avg = self.calculate_average()
        if avg >= 10:
            total_credits = sum(u.credit for u in self._units)
        else:
            total_credits = sum(u.calculate_credits() for u in self._units)
        return total_credits