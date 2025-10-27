from module import Module

if __name__ == "__main__":
    m = Module(name="SE", title="Systeme d'exploitation", coef=2, credit=3, hours_lecture=1.5, hours_td=1.5,
               hours_tp=1.5)

    print(m.summary())
    m.set_grade(tp=10,td=13,exam=9)
    print(f"Average = {m.calculate_average()}")
    print(f"Credits = {m.calculate_credits()}")
