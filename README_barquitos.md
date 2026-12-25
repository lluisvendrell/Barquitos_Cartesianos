# Barquitos Cartesianos

El juego de hundir la flota en el plano de coordenadas. Los barcos se sitúan en las intersecciones y cada disparo es un punto (x, y): primero la horizontal y después la vertical.

## Modos

| Modo | Para qué sirve |
|---|---|
| Modo Aprendizaje | 10 barcos objetivo para practicar coordenadas. Al final resume los errores: x e y cambiadas, signos y otros |
| Plano de 0 a 10 | Partida contra la máquina con números positivos |
| Plano de −5 a 5 | Cuatro cuadrantes, con puntos más separados |
| Plano de −10 a 10 | Cuatro cuadrantes, el plano más grande |
| Contra un compañero | Dos pantallas, con los disparos dichos en voz alta |

## Perfil y niveles

Cada jugador elige nombre y avatar. La máquina es un robot 🤖.

**Aventura** es el modo principal. Cada victoria sube un nivel, con un aura nueva; perder no baja. Ganar el nivel 10 da la corona.

| Nivel | Plano | Barcos (puntos) | La máquina |
|---|---|---|---|
| 1 a 3 | 0 a 10 | 4 · 3 · 2 · 2 · 1 | Casi siempre al azar |
| 4 a 6 | −5 a 5 | 4 · 3 · 3 · 2 · 2 · 1 · 1 | A veces persigue tus barcos |
| 7 a 9 | −10 a 10 | 5 · 4 · 4 · 3 · 3 · 3 · 2 · 2 · 2 · 2 | Casi siempre con estrategia |
| 10 | −10 a 10 | Los mismos | Siempre con estrategia |

Al subir de nivel hay un **reto de coordenadas** de un minuto (hasta 8 preguntas), que se puede saltar. Al conseguir la corona se puede descargar un **diploma**.

Los **planos libres** no suben nivel. Ahí se elige la máquina: fácil, normal o difícil.

En **Mi perfil** están el nombre, el avatar, las auras y el diploma. Un camino de diez casillas muestra los niveles superados y lo que falta para la corona.

Al terminar contra la máquina, una ventana muestra el resultado, los aciertos y el porcentaje de precisión. La mejor marca se guarda para cada plano y solo cuenta en partidas ganadas.

**Reiniciar mi progreso** (en Mi perfil) sirve para dispositivos compartidos.

## Reglas

- Los barcos van en horizontal o vertical y **no pueden tocarse**, ni en diagonal.
- **Quien toca un barco vuelve a disparar** hasta que falle.
- Al hundir un barco, los puntos de alrededor se marcan como agua.
- Gana quien hunde antes toda la flota contraria.

## Flota (10 barcos)

| Plano | Puntos por barco |
|---|---|
| 0 a 10 y −5 a 5 | 4 · 3 · 3 · 2 · 2 · 2 · 1 · 1 · 1 · 1 |
| −10 a 10 | 5 · 4 · 4 · 3 · 3 · 3 · 2 · 2 · 2 · 2 |

## Jugar en pareja

1. El primer jugador elige el plano y pulsa **Crear código** (por ejemplo, B-4821).
2. El segundo escribe el mismo código. Cada uno elige un jugador distinto, 1 o 2.
3. Empieza el jugador 1. Dice el punto en voz alta y lo marca en **Tus disparos**.
4. El otro lo marca en **Tu flota** y lee la respuesta: agua, tocado o tocado y hundido.
5. Se ilumina el plano que está esperando un dato.

Comparad siempre el **turno** y el número de **control**: deben ser iguales en las dos pantallas. Si no lo son, pulsad **Deshacer disparo**.

Al terminar, una ventana dice quién ha ganado. **Ver los planos** muestra las dos flotas para resolver dudas. **Revancha** pasa al código siguiente y cambia quién empieza: deben pulsarla los dos.

Las flotas se colocan solas a partir del código. No es un sistema a prueba de trampas.

## Controles

- Colocar barcos: tocar el plano o arrastrarlos. Tocar un barco lo gira y Mayús + clic lo quita. **R** cambia la orientación.
- Disparar: tocar un punto o escribir sus coordenadas. En pantalla táctil, confirmar con **Disparar**.
- Teclado: flechas para mover la mira y **Enter** para disparar. Con la flota completa, **Enter** empieza la partida.

## Cómo ejecutarlo

```bash
pip install streamlit
streamlit run barquitos_app.py
```

Las preferencias y las estadísticas se guardan en el navegador de cada dispositivo.
