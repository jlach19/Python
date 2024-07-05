# Annio Bisiesto

# 1era forma

def is_leap_one_way(year):
    leap = False
    
    if year % 4 == 0:
        leap = True
        if year % 100 == 0:
            leap = False
            if year % 400 == 0:
                leap = True
    return leap

year = int(input())
print(is_leap_one_way(year))

# 2da forma

def is_leap_two_way (year):
    if year % 4 == 0:
        if year % 100 == 0:
            if year % 400 == 0:
                return True
            else:
                return False
        else:
            return True
    else:
        return False

# aqui tenemos varios return, apenas se ejecute un return los demas se ignoraran.
year = int(input())
print(is_leap_two_way(year))