strs = strs = ["dog","racecar","car"]
print(strs)

tamano_strs = len(strs)
list = []
valor = True
i = 0

while (valor == True ):
    copia = list[:]

    if not list: # Si la lista es vacia
        for word in strs:
            list[len(list):] = [word[i]]
    else:
        for k in range(len(list)):
            list[k] = list[k] + strs[k][i] 

    print(list)
    valor = list.count(list[0]) == len(list)

    if valor == False:
        if copia == []:
            print("")
        else:
            print(copia[0])
        break
    else:
        i = i + 1

# Otra forma 
class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        if not strs:
            return ""
        prefix = strs[0]
        for string in strs[1:]:
            while string.find(prefix) != 0: # se utiliza para buscar la posición de la primera aparición de un prefijo en una cadena. Devuelve el índice de la primera ocurrencia del prefijo en la cadena
                prefix = prefix[:-1] #Elimina el ultimo caracter de la cadena
                if not prefix: # si la cadena es vacia
                    return ""
        return prefix


        

        