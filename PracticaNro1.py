def MenuInteractivo():
    productos = [] 

    while True:
        print("""
        ---> Bienvenido a nuestro SISTEMA <---
        1. Sumar 2 numeros
        2. Crear una coleccion de productos para un mercado
        3. Agregar un nuevo producto a la coleccion
        4. Mostrar el producto de precio mas bajo
        5. Salir
        """)

        opcion = int(input("Seleccione una opcion: "))

        if opcion == 1:
            num1 = float(input("Ingrese el primer numero: "))
            num2 = float(input("Ingrese el segundo numero: "))
            print("La suma es:", num1 + num2)

        elif opcion == 2:
            productos.clear()
            cantidad = int(input("Cuantos productos desea ingresar: "))
            
            for i in range(cantidad):
                nombre = input(f"Nombre del producto {i+1}: ")
                precio = float(input("Precio del producto: "))
                productos.append({"nombre": nombre, "precio": precio})
            print("Coleccion de productos creada correctamente")

        elif opcion == 3:
            nombre = input("Nombre del nuevo producto: ")
            precio = float(input("Precio del producto: "))
            productos.append({"nombre": nombre, "precio": precio})
            print("Producto agregado correctamente")

        elif opcion == 4:
            if not productos:
                print("No hay productos registrados")
            else:
                barato = min(productos, key=lambda p: p["precio"])
                print("Producto mas barato:")
                print("Nombre:", barato["nombre"])
                print("Precio:", barato["precio"])

        elif opcion == 5:
            print("Saliendo del sistema...")
            break

        else:
            print("Opcion no valida")

MenuInteractivo()