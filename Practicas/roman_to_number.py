def romanToInt(s):
        number_list = list()
        number = 0
        for i in s:
            if i == 'M':
                number_list.append(1000)
            elif i == 'D':
                number_list.append(500)
            elif i == 'C':
                number_list.append(100)
            elif i == 'L':
                number_list.append(50)
            elif i == 'X':
                number_list.append(10)
            elif i == 'V':
                number_list.append(5)
            elif i == 'I':
                number_list.append(1)
        
        print(number_list)                
        skip = False # Con esta variable haremos un salto en la sig iteracion
        if len(number_list) == 1:
            return number_list[0]
        else:
            for i in range(1, len(number_list)):
                if skip == True:
                    if i == len(number_list) - 1:
                        print('Se cumple ultimo elemento')
                        number += number_list[i]
                    skip = False
                    continue
                                
                if number_list[i - 1] < number_list[i]:
                    number += number_list[i] - number_list[i - 1]
                    print(number)
                    skip = True
                elif number_list[i - 1] >= number_list[i]:
                    number += number_list[i - 1]
                    print(number)
                    
                    if i == len(number_list) - 1:
                        print('Se cumple ultimo elemento')
                        number += number_list[i]               

        return number

# Otra forma que encontre de otra persona
def romanToInt2( s):
        m = {
            'I': 1,
            'V': 5,
            'X': 10,
            'L': 50,
            'C': 100,
            'D': 500,
            'M': 1000
        }
        
        ans = 0
        
        for i in range(len(s)):
            if i < len(s) - 1 and m[s[i]] < m[s[i+1]]:
                ans -= m[s[i]]
            else:
                ans += m[s[i]]
        
        return ans

print(romanToInt2('MCMXCIV'))