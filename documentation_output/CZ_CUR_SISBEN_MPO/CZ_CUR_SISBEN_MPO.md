# CZ_CUR_SISBEN_MPO

## Resumen del documento:

- **Tabla principal:** SPE.CZ_CUR_SISBEN_MPO
- **Operaciones:** CREATE TABLE
- **Columnas:** 2
- **Triggers:** 0
- **Indexaciones:** 1
- **Inserciones:** 0
- **Tablas relacionadas:** 0

## Columnas tabla principal:

- CUR_ID NUMBER(12,0)
- MPO_ID NUMBER(9,0)

## Dominios:

- No aplica

## Accesos:

- No aplica

## Triggers:

- No aplica

## Indices:

```sql
CREATE UNIQUE INDEX CZ_CURXMPO_UK ON SPE.CZ_CUR_SISBEN_MPO (CUR_ID,MPO_ID);
```


## Tablas relacionadas:

- No aplica

## Consultas de poblamiento de datos:

- No aplica