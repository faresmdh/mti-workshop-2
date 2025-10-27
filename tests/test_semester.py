from module import Module
from semester import Semester
from unit import Unit

if __name__ == "__main__":
    m1 = Module(name="SE", title="Systeme d'exploitation", coef=2, credit=3, hours_lecture=1.5, hours_td=1.5,
               hours_tp=1.5)
    m2 = Module(name="MTI", title="MTI", coef=3, credit=6, hours_lecture=1.5, hours_tp=1.5)
    m3 = Module(name="BDD", title="BDD", coef=1, credit=2, hours_lecture=1.5,exam_percent=100,continous_percent=0)


    m1.set_grade(tp=12,td=11,exam=8.5)
    m2.set_grade(tp=15,exam=10)
    m3.set_grade(exam=11)

    u1 = Unit("Unit 1","Unit 1",[m1,m2])
    u2 = Unit("Unit 2","Unit 2",[m3])

    s = Semester("Semester 1","S01",[u1,u2])

    print(s.name)
    print(f"Average = {s.calculate_average()}")
    print(f"Credits = {s.calculate_credits()}")
