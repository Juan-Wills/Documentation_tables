# CZ_CUR_ETD_NFORM

## Resumen del documento:

- **Tabla principal:** SPE.CZ_CUR_ETD_NFORM
- **Operaciones:** CREATE TABLE
- **Columnas:** 4
- **Triggers:** 0
- **Indexaciones:** 1
- **Inserciones:** 0
- **Tablas relacionadas:** 0

## Columnas tabla principal:

- CUR_ID NUMBER(12,0)
- ENF_ID NUMBER(7,0)
- CCN_FORMACION_SENA NUMBER(1,0)
- CCN_TERMINADO NUMBER(1,0)

## Dominios:

- No aplica

## Accesos:

- No aplica

## Triggers:

- No aplica

## Indices:

```sql
CREATE UNIQUE INDEX CZ_CURXENF_UK ON SPE.CZ_CUR_ETD_NFORM (CUR_ID,ENF_ID);
```


## Tablas relacionadas:

- No aplica

## Consultas de poblamiento de datos:

- No aplica