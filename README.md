# Sistema de Analytics Query (Python)

Este proyecto construye una consulta SQL dinamicamente a partir de:

- Un esquema analitico registrado en memoria.
- Una definicion de consulta (metricas, agregaciones y filtros).

El punto de entrada es `main.py`.

## Estructura

- [main.py](main.py): inicializa el sistema, registra el esquema y ejecuta el procesador de consulta.
- [analyticsService.py](analyticsService.py): define `AnalyticsService` y el esquema de ejemplo `performance_review_example`.
- [analyticsQueryService.py](analyticsQueryService.py): transforma `queryData` en un SQL final.

## Requisitos

- Python 3.9+ (no usa dependencias externas).

## Como ejecutar

Desde la raiz:

```bash
python3 main.py
```


