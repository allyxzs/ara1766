# ARA 1766 — Registro de Entrenamiento Ecuestre

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Aires, carga semanal y cuidado del caballo en un registro junto a la pista.**

## Qué hace

Sesiones de monta por aire, carga semanal y lista de cuidados — local y privado. Ingresa los números en la interfaz web o en un archivo JSON; el núcleo calcula el resumen, una recomendación y el gráfico — todo localmente, solo biblioteca estándar, cero dependencias.

## Demo (determinista, offline)

```text
weekly_min 176 min
load_week 296
care_pct 88%
balance 81
session_min 44 min
walk_share 45%
trot_share 41%
canter_share 14%
recommendation @rec_balanced
```

## Captura de la interfaz

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Cómo ejecutar

```sh
./bin/ara1766 demo
./bin/ara1766 log exemplo/sessoes.json
./bin/ara1766 grafico assets/grafico.svg
./bin/ara1766 serve   # http://127.0.0.1:17660
```

La interfaz es trilingüe (EN/PT/ES) con selector visible; el inglés es el predeterminado y la elección se guarda en localStorage.

## API

| Ruta | Descripción |
|---|---|
| `GET /` | Interfaz web trilingüe |
| `GET /api/health` | `{"ok":true,"agente":"ara1766","porta":17660}` |
| `GET /api/demo` | Resultado de la demo determinista |
| `POST /api/log` | JSON de entrada (ver `exemplo/sessoes.json`) → JSON de resumen |

## Pruebas

```sh
make check   # pruebas + diff del gráfico determinista + demo + ejemplo
```

## Privacidad

El servidor escucha solo en `127.0.0.1:17660`. Sin red externa, sin CDN, sin telemetría; tus números nunca salen de esta máquina.

## Límites honestos

Los puntos de carga son una heurística simple de registro, no una prescripción veterinaria ni de acondicionamiento. Observa al caballo, no solo los números.

## Licencia

MIT — Copyright (c) 2026 allyxzs. Ver [LICENSE](LICENSE).
