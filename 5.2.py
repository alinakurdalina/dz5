import random
import math
import statistics

numbers = [random.randint(1, 100) for _ in range(100)]
mean = statistics.mean(numbers)
median = statistics.median(numbers)
stdev = statistics.stdev(numbers)

sum_numbers = sum(numbers)
sqrt_sum = round(math.sqrt(sum_numbers), 2)

print(f"Среднее: {mean:.2f}, Медиана: {median}, Стандартное отклонение: {stdev:.2f}, Корень из суммы: {sqrt_sum}")