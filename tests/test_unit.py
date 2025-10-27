from module import Module
from unit import Unit

if __name__ == "__main__":
    m1 = Module(name="SE", title="Systeme d'exploitation", coef=2, credit=3, hours_lecture=1.5, hours_td=1.5,
               hours_tp=1.5)
    m2 = Module(name="MTI", title="MTI", coef=3, credit=6, hours_lecture=1.5, hours_tp=1.5)


    m1.set_grade(tp=10,td=13,exam=9)
    m2.set_grade(tp=9,exam=10.5)

    u = Unit("Unit 1","Unit 1",[m1,m2])

    print(u.name)
    print(f"Average = {u.calculate_average()}")
    print(f"Credits = {u.calculate_credits()}")
