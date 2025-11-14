import rsa

mensaje_global = ""
hash_global = ""
comprimido_global = ""
firma_global = b""
public_key = None
private_key = None
codigos_global = {}

def fnv1_hash(texto):
    h = 2166136261
    for c in texto.encode():
        h = (h * 16777619) & 0xffffffff
        h ^= c
    return str(h)

def contar_caracteres(texto):
    frec = {}
    for c in texto:
        if c not in frec:
            frec[c] = 0
        frec[c] += 1
    return frec

class Nodo:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

def crear_arbol(frecuencias):
    nodos = [Nodo(c, f) for c, f in frecuencias.items()]
    while len(nodos) > 1:
        nodos = sorted(nodos, key=lambda x: x.freq)
        left = nodos.pop(0)
        right = nodos.pop(0)
        nuevo = Nodo(None, left.freq + right.freq)
        nuevo.left = left # type: ignore
        nuevo.right = right # type: ignore
        nodos.append(nuevo)
    return nodos[0]

def generar_codigos(nodo, codigo="", codigos=None):
    if codigos is None:
        codigos = {}
    if nodo:
        if nodo.char is not None:
            codigos[nodo.char] = codigo
        generar_codigos(nodo.left, codigo + "0", codigos)
        generar_codigos(nodo.right, codigo + "1", codigos)
    return codigos

def comprimir(texto):
    frec = contar_caracteres(texto)
    arbol = crear_arbol(frec)
    codigos = generar_codigos(arbol)
    comprimido = "".join(codigos[c] for c in texto)
    return comprimido, codigos

def descomprimir(bits, codigos):
    inv = {v: k for k, v in codigos.items()}
    actual = ""
    resultado = ""
    for b in bits:
        actual += b
        if actual in inv:
            resultado += inv[actual]
            actual = ""
    return resultado

def menu():
    global mensaje_global, hash_global, comprimido_global
    global firma_global, public_key, private_key, codigos_global

    while True:
        print("\n===== MENU DE SEGURIDAD =====")
        print("1. Ingresar mensaje")
        print("2. Calcular hash FNV-1")
        print("3. Comprimir mensaje (Huffman)")
        print("4. Firmar hash con clave privada RSA")
        print("5. Simular envío")
        print("6. Descomprimir y verificar firma")
        print("7. Salir")
        op = input("Elige una opción: ").strip()

        if op == "1":
            mensaje_global = input("Ingresa el mensaje: ").strip()
            if mensaje_global == "":
                print("No puedes ingresar un mensaje vacío.")
            else:
                print("Mensaje guardado.")

        elif op == "2":
            if mensaje_global == "":
                print("Error: primero ingresa un mensaje.")
            else:
                hash_global = fnv1_hash(mensaje_global)
                print("Hash FNV-1 generado:", hash_global)

        elif op == "3":
            if mensaje_global == "":
                print("Error: primero ingresa un mensaje.")
            else:
                comprimido_global, codigos_global = comprimir(mensaje_global)
                print("Mensaje comprimido generado correctamente.")

        elif op == "4":
            if hash_global == "":
                print("Error: primero calcula el hash.")
            else:
                try:
                    public_key, private_key = rsa.newkeys(512)
                    firma_global = rsa.sign(hash_global.encode(), private_key, "SHA-256")
                    print("Firma digital generada correctamente.")
                except:
                    print("Error al generar firma RSA.")

        elif op == "5":
            if comprimido_global == "" or firma_global == b"":
                print("Error: primero genera el comprimido y la firma.")
            else:
                print("\n===== MENSAJE PARA ENVIAR =====")
                print("COMPRIMIDO:")
                print(comprimido_global)
                print("\nCODIGOS HUFFMAN:")
                print(codigos_global)
                print("\nFIRMA (bytes):")
                print(firma_global)
                print("\nCLAVE PUBLICA (RSA):")
                print(public_key.save_pkcs1().decode()) # type: ignore

        elif op == "6":
            print("Pega el mensaje comprimido:")
            recibido_comprimido = input().strip()

            if not all(c in "01" for c in recibido_comprimido):
                print("Error: el mensaje comprimido solo puede contener 0 y 1.")
                continue

            print("Pega el diccionario Huffman (ejemplo {'a':'0','b':'10'}):")
            recibido_codigos_txt = input().strip()
            try:
                recibido_codigos = eval(recibido_codigos_txt)
                if not isinstance(recibido_codigos, dict):
                    print("Error: el diccionario debe tener formato de diccionario Python.")
                    continue
            except:
                print("Error: diccionario inválido.")
                continue

            print("Pega la firma (formato b'...'):")
            recibido_firma_txt = input().strip()
            try:
                recibido_firma = eval(recibido_firma_txt)
            except:
                print("Error: firma no válida.")
                continue

            print("Pega la clave pública RSA:")
            try:
                recibido_pub = rsa.PublicKey.load_pkcs1(input().encode())
            except:
                print("Error: clave pública inválida.")
                continue

            try:
                recuperado = descomprimir(recibido_comprimido, recibido_codigos)
                print("\nMensaje descomprimido:", recuperado)
            except:
                print("Error al descomprimir. Datos Huffman incorrectos.")
                continue

            hash_recibido = fnv1_hash(recuperado)

            try:
                rsa.verify(hash_recibido.encode(), recibido_firma, recibido_pub)
                print("Mensaje auténtico. No fue alterado.")
            except:
                print("Mensaje alterado o firma inválida.")

        elif op == "7":
            print("Saliendo del programa...")
            break

        else:
            print("Opción inválida. Intenta nuevamente.")

menu()
