# CZ_CURXPES

## Resumen del documento:

- **Tabla principal:** SPE.CZ_CURXPES
- **Operaciones:** CREATE TABLE
- **Columnas:** 2
- **Triggers:** 0
- **Indexaciones:** 1
- **Inserciones:** 0
- **Tablas relacionadas:** 0

## Columnas tabla principal:

- CUR_ID NUMBER(12,0)
- PES_ID NUMBER(3,0)

## Dominios:

- No aplica

## Accesos:

- No aplica

## Triggers:

- No aplica

## Indices:

```sql
CREATE UNIQUE INDEX CZ_CURXPES_UK ON SPE.CZ_CURXPES (CUR_ID,PES_ID);
```


## Tablas relacionadas:

- No aplica

## Consultas de poblamiento de datos:

- No aplica