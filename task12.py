class Employee:
    def __init__(self, name, base):
        self.name = name
        self.base = base

    def total_salary(self):
        return self.base


class Manager(Employee):
    def __init__(self, name, base, bonus):
        super().__init__(name, base)
        self.bonus = bonus

    def total_salary(self):
        return self.base * (1 + self.bonus / 100)


class Developer(Employee):
    def __init__(self, name, base, proj):
        super().__init__(name, base)
        self.proj = proj

    def total_salary(self):
        return self.base + self.proj * 500


class Intern(Employee):
    pass


p = input().split()

if p[0] == "Manager":
    e = Manager(p[1], int(p[2]), int(p[3]))
elif p[0] == "Developer":
    e = Developer(p[1], int(p[2]), int(p[3]))
else:
    e = Intern(p[1], int(p[2]))

print(f"Name: {e.name}, Total: {e.total_salary():.2f}")
