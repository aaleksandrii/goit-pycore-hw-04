def total_salary(path: str) -> tuple[int, float]:
    employees_length = 0
    total_salary_amount = 0

    try:
        with open(path, encoding='utf-8') as salary_list:
            for line in salary_list:
                _, salary = line.strip().split(',')

                employees_length += 1
                total_salary_amount += int(salary)

        average_salary_amount = float(total_salary_amount / employees_length)
        return total_salary_amount, average_salary_amount
    except (FileNotFoundError, ZeroDivisionError, ValueError) as e:
        print(e)
        return 0, 0
