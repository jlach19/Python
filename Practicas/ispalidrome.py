class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """
        if not x >= 0:
            return False
        
        
        x_string = str(x)
        
        arr_1 = []
        arr_2 = []

        for i in x_string:
            arr_1.append(i)
            arr_2.append(i)
            
        arr_2.reverse()
        
        for i in range(len(x_string)):
            if arr_1[i] != arr_2[i]:
                return False
        
        return True
    
solution = Solution()

# Prueba la función con varios valores
print(solution.isPalindrome(121)) # Debería imprimir: True
print(solution.isPalindrome(-121)) # Debería imprimir: False
print(solution.isPalindrome(10)) # Debería imprimir: False
print(solution.isPalindrome(-101)) # Debería imprimir: False


