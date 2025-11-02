base_de_datos={}
def iniciar_sesion():
  while True:
    user=input("Ingrese su usuario:")
    contrasenia=input("Ingrese su contraseña:")
    if user=="" or contrasenia=="":
      print("Debe ingresar un usuario y contraseña")
      continue
    elif len(contrasenia)<8:
      print("La contraseña debe tener al menos 8 caracteres")
      continue
    else:
      print("Te has registrado exitosamente")
  def guardar():
    base_de_datos[user]= contrasenia
    print("La información se ha guardado exitosamente")
  def mostrar():
    datos=base_de_datos.items()
    for clave,valor in datos:
      print(clave,":", valor)
  while True:
    opcion = input('''
        MENU
    1. Iniciar Sesión
    2. Guardar
    3. Mostrar
    4. Salir
    Elija una opcion: ''')
    if opcion=='1':
      iniciar_sesion()
    elif opcion=='2':
      guardar()
    elif opcion=='3':
      mostrar()
    elif opcion=='4':
      break
    else:
      print("Ingrese una opcion valida")