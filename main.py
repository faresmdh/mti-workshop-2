# Example usage (for demonstration)
import csv
from sys import modules

from module import Module
from semester import Semester
from unit import Unit


def modules_to_nested_dict(csv_file):
    data = {"S1": {}, "S2": {}}
    with(open(csv_file, encoding="utf-8")) as f:
        reader = csv.DictReader(f, delimiter=";")
        for row in reader:
            semester = row['semester']
            unit = row['unit']
            module = {
                "module_name": row['module_name'],
                "module_title": row['module_title'],
                "coef": int(row['coef']),
                "credit": int(row['credit']),
                "hours_lecture": float(row['hours_lecture']),
                "hours_td": float(row['hours_td']),
                "hours_tp": float(row['hours_tp']),
                "teaching_mode": row['teaching_mode'],
                "continous_percent": int(row['continous_percent']),
                "exam_percent": int(row['exam_percent'])
            }
            if not unit in data[semester]:
                data[semester][unit] = []
            data[semester][unit].append(module)
    return data


def nested_dict_to_s_u_m(data):
    semesters = []
    for semester, units in data.items():
        s = Semester(semester,semester,[])
        for unit, modules in units.items():
            u = Unit(unit,unit,[])
            for info in modules:
                m = Module(info['module_name'], info['module_title'], info['coef'], info['credit'], info['hours_lecture'], info['hours_td'],
                           info['hours_tp'], info['teaching_mode'], info['continous_percent'], info['exam_percent'])
                u.add_module(m)
            s.add_unit(u)
        semesters.append(s)
    return semesters


if __name__ == "__main__":
    module_file = "modules.csv"
    data = modules_to_nested_dict(module_file)
    semestersList = nested_dict_to_s_u_m(data)
    # Testing the first semester
    for s in semestersList:
        for u in s._units:
            for m in u._modules:
                if m.name == "RCB":
                    m.set_grade(exam = 12, td = 10, tp = 9)
                elif m.name == "AlgoAv":
                    m.set_grade(exam = 10,  tp = 12)
                elif m.name == "SE":
                    m.set_grade(exam = 8,  td = 14)
                elif m.name == "AMSI":
                    m.set_grade(exam = 10, tp = 14)
                elif m.name == "AABD":
                    m.set_grade(exam = 9, tp = 12.5)
                elif m.name == "MTI":
                    m.set_grade(exam = 11, tp = 15.5)
                elif m.name == "scvv":
                    m.set_grade(exam = 13.5, tp = 8.5)
                elif m.name == "cloud":
                    m.set_grade(exam = 14)
                print(f"* {m.name}: Average = {m.calculate_average()} - Credit = {m.calculate_credits()}")
            print(f"** {u.name}: Average = {u.calculate_average()} - Credit = {u.calculate_credits()}")
        print(f"*** {s.name}: Average = {s.calculate_average()} - Credit = {s.calculate_credits()}")
        break


