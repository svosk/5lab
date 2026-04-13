import random
import datetime
import array

# массив 10 случайных дат за 5 лет
today = datetime.date.today()
five_years_ago = today - datetime.timedelta(days=5*365)

dates = array.array('Q')  #хранение timestamp (в секундах)
for _ in range(10):
    random_date = five_years_ago + datetime.timedelta(
        days=random.randint(0, 5*365)
    )
    # save timestamp (целое число секунд)
    dates.append(int(random_date.strftime("%s")))

# timestamp в даты для вывода
date_objects = [datetime.date.fromtimestamp(ts) for ts in dates]

# разница в днях между соседними датами
for i in range(len(date_objects) - 1):
    diff = abs((date_objects[i+1] - date_objects[i]).days)
    print(f"разница между {date_objects[i]} и {date_objects[i+1]}: {diff} дней")
