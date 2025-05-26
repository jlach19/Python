#Decorador que comprueba si un empleado tiene un rol específico
def check_access(required_role):
    def decorator(func):
        def wrapper(employee):
            #Si el rol del empleado coincide con el rol requerido
            if employee.get('role') == required_role:
                return func(employee)
            else:
                print(f'ACCESO DENEGAGO. Solo {required_role} pueden realizar esta acción')
        return wrapper
    return decorator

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