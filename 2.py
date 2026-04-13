import random
import math
import statistics

# рандом список 100 чисел
numbers = [random.randint(1, 100) for i in range(100)]

# Вычисляем требуемые показатели
mean_value = statistics.mean(numbers)
median_value = statistics.median(numbers)
stdev_value = statistics.stdev(numbers)
sum_of_numbers = sum(numbers)
sqrt_sum = math.sqrt(sum_of_numbers)

# вывод с округлением до двух знаков после запятой
print(f"среднее: {mean_value:.2f}, медиана: {median_value:.1f}, "
      f"стандартное отклонение: {stdev_value:.2f}, корень из суммы: {sqrt_sum:.2f}")
