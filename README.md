# Examen_Final_Estructuras2
MANUAL DE USUARIO – SISTEMA DE MENSAJERÍA SEGURA

INTRODUCCIÓN Este sistema permite enviar y verificar mensajes de forma
segura utilizando los mecanismos de Hash FNV-1, compresión Huffman y
firma digital RSA. El programa funciona mediante un menú interactivo en
la consola y guía al usuario paso a paso en el proceso de protección,
envío y validación de un mensaje.

REQUISITOS - Python 3.13.3 o superior. - Archivo de programa:
Examen_final.py

EJECUCIÓN DEL PROGRAMA Para iniciar el sistema, abra una consola y
ejecute: python Examen_final.py

EJEMPLO DE USO DEL PROGRAMA

Este ejemplo muestra cómo un usuario puede utilizar el sistema paso a paso para proteger, enviar y verificar un mensaje seguro mediante hash FNV-1, compresión Huffman y firma digital RSA.

El usuario ejecuta el programa desde la consola:
python Examen_final.py

En el menú principal, elige la opción 1 para ingresar un mensaje:
Opción elegida: 1
Ingresa el mensaje:
Hola este es un mensaje secreto

El mensaje queda almacenado.

En el menú, elige la opción 2 para calcular el hash FNV-1:
Opción elegida: 2
Hash FNV-1 generado: 4175087541 --> (Ejemplo)

Este hash representa el contenido del mensaje. Si el mensaje cambia, el hash también cambia.

El usuario elige la opción 3 para comprimir el mensaje usando Huffman:
Opción elegida: 3
Mensaje comprimido generado correctamente.

El programa almacena internamente:

El mensaje comprimido en bits.

El diccionario Huffman necesario para reconstruirlo.

El usuario elige la opción 4 para firmar el hash con RSA:
Opción elegida: 4
Firma digital generada correctamente.

El sistema genera automáticamente:

Una clave privada RSA.

Una clave pública RSA.

Una firma digital basada en el hash del mensaje.

El usuario selecciona la opción 5 para simular el envío del mensaje:
Opción elegida: 5

El programa muestra:

El mensaje comprimido.

El diccionario Huffman.

La firma digital en formato de bytes.

La clave pública en formato RSA.

Estos datos deben ser enviados al receptor para que pueda verificar el mensaje. No se envía la clave privada.

Ejemplo de datos enviados:
COMPRIMIDO:
01001010110010101011100101

CODIGOS HUFFMAN:
{'H': '010', 'o': '11', 'l': '110', ...}

FIRMA:
b'\x93\xa4\x11...'

CLAVE PUBLICA:
-----BEGIN RSA PUBLIC KEY-----
MIIBCgKCAQE...
-----END RSA PUBLIC KEY-----

El receptor inicia su copia del programa y elige la opción 6:
Opción elegida: 6

El programa solicita los siguientes datos en orden:

Mensaje comprimido.

Diccionario Huffman.

Firma digital.

Clave pública RSA.

El receptor copia y pega exactamente los datos enviados.

Ejemplo de entrada del receptor:
Pega el mensaje comprimido:
01001010110010101011100101

Pega el diccionario Huffman:
{'H': '010', 'o': '11', 'l': '110', ...}

Pega la firma:
b'\x93\xa4\x11...'

Pega la clave pública:
-----BEGIN RSA PUBLIC KEY-----
MIIBCgKCAQE...
-----END RSA PUBLIC KEY-----

El programa del receptor realiza automáticamente:

La descompresión del mensaje usando Huffman.

El recálculo del hash FNV-1 del mensaje descomprimido.

La verificación de la firma digital usando la clave pública.

Salida del sistema:
Mensaje descomprimido: Hola este es un mensaje secreto
Mensaje auténtico. No fue alterado.

Si el mensaje hubiese sido modificado en la transmisión, el programa respondería:
Mensaje alterado o firma inválida.

Este flujo completo demuestra cómo funciona el sistema de seguridad, desde el envío hasta la verificación y validación final del mensaje.

CONCLUSIÓN El sistema permite proteger y verificar mensajes mediante
hashing, compresión y firma digital. La estructura por pasos facilita el
uso incluso para usuarios sin experiencia técnica. Representa un flujo
básico pero funcional de un sistema de mensajería segura.
