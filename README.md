# Juego-Invasion-Espacial

Invasión Espacial (Python + Pygame)

Este es un juego sencillo tipo Space Invaders hecho en Python usando Pygame.
El jugador controla un cohete, dispara balas y debe eliminar a los enemigos antes de que bajen demasiado.

🎮 ¿Qué hace el juego?

Muestra un jugador que se mueve a la izquierda y derecha.

Permite disparar balas con la barra espaciadora.

Tiene enemigos que se mueven y bajan poco a poco.

Detecta colisiones entre balas y enemigos.

Lleva un puntaje.

Muestra “Juego Terminado” cuando un enemigo llega abajo.

Tiene música y efectos de sonido.

▶️ Cómo ejecutarlo

Instala Pygame:

pip install pygame


Asegúrate de que la carpeta assets/ esté en el mismo lugar que el archivo .py.

Ejecuta el juego:

python main.py

🕹️ Controles

** ← ** mover a la izquierda

** → ** mover a la derecha

SPACE disparar



👍 Descripción rápida del código

El jugador y los enemigos se mueven con valores simples.

Cada bala es un diccionario con su posición.

Las colisiones se calculan con distancia.

El puntaje aumenta al eliminar un enemigo.