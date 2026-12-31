# Barquitos Cartesianos

El juego de hundir la flota en el plano de coordenadas. Los barcos se sitúan en las intersecciones y cada disparo es un punto (x, y): primero la horizontal y después la vertical.

## Modos

| Modo | Para qué sirve |
|---|---|
| Modo Aprendizaje | 10 barcos objetivo para practicar coordenadas, en sitios distintos en cada partida (salvo el origen, que siempre es (0, 0)). Al final resume los errores: x e y cambiadas, signos y otros |
| Plano de 0 a 10 | Partida contra la máquina con números positivos |
| Plano de −5 a 5 | Cuatro cuadrantes, con puntos más separados |
| Plano de −10 a 10 | Cuatro cuadrantes, el plano más grande |
| Contra un compañero | Cada uno coloca sus barcos y los disparos se dicen en voz alta |

## Perfil y niveles

Cada jugador elige nombre y mascota. La máquina es un robot 🤖.

**Aventura** es el modo principal. Cada victoria sube un nivel, con un aura nueva; perder no baja. Ganar el nivel 10 da la corona.

| Nivel | Plano | Barcos (puntos) | La máquina |
|---|---|---|---|
| 1 a 3 | 0 a 10 | 4 · 3 · 2 · 2 · 1 | Casi siempre al azar |
| 4 a 6 | −5 a 5 | 4 · 3 · 3 · 2 · 2 · 1 · 1 | A veces persigue tus barcos |
| 7 a 9 | −10 a 10 | 5 · 4 · 4 · 3 · 3 · 3 · 2 · 2 · 2 · 2 | Casi siempre con estrategia |
| 10 | −10 a 10 | Los mismos | Siempre con estrategia |

Al subir de nivel hay un **reto de coordenadas** de un minuto (hasta 8 preguntas), que se puede saltar. Tres de ellas son sobre puntos de los ejes, como (0, 4) o (−3, 0). Al conseguir la corona se puede descargar un **diploma**.

Los **planos libres** no suben nivel. Ahí se elige la máquina: fácil, normal o difícil.

En **Mi perfil** están la mascota con su aura, el nombre, la corona, el diploma y el mejor resultado del Modo Aprendizaje. Un camino de diez casillas, separado por planos, muestra los niveles superados, la mejor precisión y lo que falta para la corona. **Editar nombre y mascota** abre una ventana aparte, y los cambios se aplican al pulsar **Guardar cambios**.

La portada, el perfil y los botones comparten estilo con Make 24 y EquilibraX.

Durante la partida contra la máquina se ven en grande, como en el duelo, tu último disparo y el de la máquina (azul si es agua, rojo si es tocado o hundido), con el turno debajo. En los planos con negativos también sale el cuadrante o el eje.

Al terminar contra la máquina, una ventana muestra el resultado, los aciertos y el porcentaje de precisión. La mejor marca se guarda para cada plano y solo cuenta en partidas ganadas.

**Reiniciar mi progreso** (en Mi perfil) sirve para dispositivos compartidos. Pide confirmación y borra también el nombre, la mascota y la partida guardada.

## Continuar la partida

En las partidas largas, el botón **Guardar partida** permite dejarlas a medias y seguir otro día. Funciona contra la máquina, en el Modo Aprendizaje y en el duelo. Desde que se pulsa, la partida guardada se actualiza tras cada disparo, y se borra al terminar.

En el menú aparece entonces una línea con **Continuar** y una **✕** para borrarla. Si no se pulsa el botón, no se guarda nada ni aparece ningún aviso. El nivel de la Aventura se guarda siempre solo.

Hay **una sola partida guardada por dispositivo**: antes de sustituirla se pide confirmación. **Reiniciar mi progreso** también la borra.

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

1. Los dos entran en **la misma app en marcha** (publicada, o en un ordenador de la misma red).
2. En **Contra un compañero**, eligen el mismo plano, pulsan **Colocar mis barcos** y después **Crear mi código**.
3. Se dicen el código de 4 letras, escriben el del otro y pulsan **Empezar duelo**. La app decide quién empieza. El nombre y la mascota viajan con el código.
4. Decid cada disparo en voz alta y comparad el **turno** y el **control**. Si no coinciden, pulsad **Deshacer disparo**.

Los códigos caducan a las 3 horas y se borran si la app se reinicia.

## Controles

- Colocar barcos: tocar el plano o arrastrarlos. Un clic o un toque en un barco puesto lo gira 90° en sentido horario alrededor de ese punto; arrastrarlo lo mueve y Mayús + clic lo quita. Si girado no cabe, se desliza lo justo; si tampoco así, se marca en rojo el barco que estorba. Los barcos se ponen en horizontal (en vertical solo si no caben de otra forma).
- Disparar: tocar un punto o escribir sus coordenadas. En pantalla táctil, al tocar salen las líneas hacia los ejes; confirmar con **Disparar**.
- Teclado: flechas para mover la mira y **Enter** para disparar. Con la flota completa, **Enter** empieza la partida.

## Cómo ejecutarlo

```bash
pip install streamlit
streamlit run barquitos_app.py
```

Las preferencias y las estadísticas se guardan en el navegador de cada dispositivo.
