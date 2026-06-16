def verificar_int(texto):
    while True:
        try:
            x = int(input(texto).strip())
            return x
        except ValueError:
            print("Por favor, informe um valor valido!")