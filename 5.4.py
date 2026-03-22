from datetime import datetime, timedelta
import random

end_date = datetime.now()
start_date = end_date - timedelta(days=5 * 365)

random_dates = []

for _ in range(10):
    random_days = random.randint(0, (end_date - start_date).days)
    random_date = start_date + timedelta(days=random_days)
    random_dates.append(random_date.strftime('%Y-%m-%d'))

random_dates.sort()

for i in range(1, len(random_dates)):
    date1 = datetime.strptime(random_dates[i - 1], '%Y-%m-%d')
    date2 = datetime.strptime(random_dates[i], '%Y-%m-%d')
    delta = (date2 - date1).days
    print(f"Разница между {random_dates[i - 1]} и {random_dates[i]}: {delta} дней")