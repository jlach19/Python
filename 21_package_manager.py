### MANEJO DE PAQUETES ###

# PIP 

import numpy # Aqui se uso en la terminal el comando pip install numpy

print(numpy.version.version)

array_numpy = numpy.array([1,2,3,4])

print(type(array_numpy))

print(array_numpy * 2)

import pandas # Aqui se uso en la terminal el comando pip install pandas

# pip list
# pip uninstall pandas
# pip show numpy

# import webbrowser # web browser module to open websites

# # list of urls: python
# url_lists = [
#     'http://www.python.org',
#     'https://www.linkedin.com/in/asabeneh/',
#     'https://github.com/Asabeneh',
#     'https://twitter.com/Asabeneh',
# ]

# # opens the above list of websites in a different tab
# for url in url_lists:
#     webbrowser.open_new_tab(url)

# pip install requests
import requests

# Vamos al paquete 
from mypackage import aritmetica

print(aritmetica.sum_two_values(2,3))
