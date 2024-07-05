from datetime import datetime # es un modulo de fechas ya incorporada en python

now = datetime.now() # Se inicializa la fecha y hora actual
def print_date(date):
    print(f'Este es el anio: {date.year}')
    print(f'Este es el mes: {date.month}')
    print(f'Este es el dia: {date.day}')
    print(f'Esta es la hora: {date.hour}')
    print(f'Este es el minuto: {date.minute}')
    print(f'Este es el segundo: {date.second}')

print_date(now)

timestamp = now.timestamp() # ovitene el valor del tiempo en Unix o tambien llamado POSIX
print(timestamp)

year_2024 = datetime(2023, 1, 5)

print_date(year_2024)

from datetime import time 

current_time_empty = time() # Me devuelve el tiempo pero todos lodatos inicializados en cero 
current_time = time(21,6,0)
current_time_2 = time(now.hour,now.minute,now.second)

print(current_time)
print(current_time_2)

from datetime import date

current_date = date(2001, 4, 19) # personalizado
print(current_date)
print(current_date.year)
print(current_date.month)
print(current_date.day)

current_date = date.today() # la fecha de hoy

print(current_date.year)
print(current_date.month)
print(current_date.day)

 # Operaciones con fechas

from datetime import timedelta

print(year_2024 - now)
print(year_2024.date() - current_date) # Observamos que para operarlos deben ser del mismo tipo de datos
print(year_2024.time())

star_timedelta =  timedelta(200, 100, 100, weeks=10)
end_timedelta =  timedelta(300, 100, 100, weeks=13)

print(end_timedelta - star_timedelta)
print(end_timedelta + star_timedelta)
