#Decorador que comprueba si un empleado tiene un rol específico
def check_access(required_role): # Es considerada como una funcion extra para pasar los argumentos, pero su nombre sera usada en la sintaxis de la llamada del "decorador" sobre la funcion que deseamos aplicarselo
    def decorator(func): # este es el verdadero decorador pero ahora recordando que tiene el valor required_role
        def wrapper(employee):
            #Si el rol del empleado coincide con el rol requerido
            if employee.get('role') == required_role:
                return func(employee)
            else:
                print(f'ACCESO DENEGAGO. Solo {required_role} pueden realizar esta acción')
        return wrapper
    return decorator # Se retorna para que pueda usarse el decorador real

def log_action(func):
    def wrapper(employee):
        print(f'Registrando acción para el empleado {employee["name"]}')
        return func(employee)
    return wrapper

# Lo siguiente sera como decir: check_access(log_action(delete_employee))
@check_access('employee')
@log_action
def delete_employee(employee):
    print(f'El empleado {employee["name"]}, ha sido eliminado')
    employee.clear()

admin = {'name': 'Carlos', 'role': 'admin'}
employee = {'name': 'Ana', 'role': 'employee'}

#delete_employee(admin)
delete_employee(employee)

if employee == {}:
    print('La lista esta vacia') # esto se ejecutara si check_access tiene como argumento employee
else:
    for key, value in employee.items():
        print(f'{key}: {value}')