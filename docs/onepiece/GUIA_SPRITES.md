# Guía de sprites

Cómo ver, editar y mejorar los sprites que voy haciendo, para devolvérmelos.

## Programa recomendado

- **LibreSprite** (gratis, Windows/Mac/Linux) o **Aseprite** (de pago). Son los mejores para pixel art con paleta.
- Alternativa en el navegador: **Piskel** (piskelapp.com) o **Pixilart**.
- En móvil: **Pixel Studio** (Android/iOS).

## Reglas obligatorias de la GBA

1. **PNG en modo indexado** con una **paleta de 16 colores** como máximo.
2. **El color 0 es el transparente** (en los sprites de mapa es el verde agua `115,197,164`). No lo uses para dibujar.
3. **No cambies el tamaño** de la imagen ni la posición de los fotogramas.
4. Todos los sprites de mapa de Luffy comparten la paleta. Si cambias un color, cambia en todos sus fotogramas (por ejemplo, en la bici o el surf).
5. Puedes **cambiar los colores de la paleta** (por ejemplo, un rojo más bonito para el chaleco) siempre que siga habiendo 16.

## Formatos

| Tipo | Tamaño | Detalle |
|---|---|---|
| Sprite de mapa (andar/correr) | 144×32 | 9 fotogramas de 16×32: abajo, arriba, lado, abajo-paso1, abajo-paso2, arriba-paso1, arriba-paso2, lado-paso1, lado-paso2. El lado mira a la **izquierda** (la derecha se genera volteando). |
| Sprite de combate de frente | 64×64 | 1 imagen, 16 colores |
| Sprite de combate de espalda | 64×64 (o 64×256 con 4 fotogramas para el protagonista) | |

## Sprites actuales

En [`docs/onepiece/sprites/`](sprites/):

- `luffy_mapa_andar_v0.png` y `luffy_mapa_correr_v0.png`: archivos reales, listos para editar.
- `luffy_mapa_v0_preview.png`: vista ampliada con la paleta numerada.

La v0 está hecha a partir del sprite de Brendan de Esmeralda (mismo estilo), con el sombrero de paja dibujado a mano, chaleco rojo, pelo negro y pantalón azul.

## Cómo devolvérmelos

1. Abre el PNG en LibreSprite o Aseprite (respeta el modo indexado).
2. Edita y guarda como PNG con el mismo nombre añadiendo tu versión, por ejemplo `luffy_mapa_andar_v1.png`.
3. Pásamelo por el chat o súbelo a `docs/onepiece/sprites/`.
4. Lo integro en el juego y te devuelvo un vídeo.

Si te es más fácil, dibuja libremente (aunque no cumpla las reglas). Yo lo adapto a 16 colores y al tamaño correcto.
