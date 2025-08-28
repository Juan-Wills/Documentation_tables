# CZ_DEMXPES 

## Resumen del documento:

- **Tabla principal:** SPE.CZ_DEMXPES
- **Operaciones:** CREATE TABLE
- **Columnas:** 2
- **Triggers:** 0
- **Indexaciones:** 1
- **Inserciones:** 0
- **Tablas relacionadas:** 0

## Columnas tabla principal:

- DEM_ID NUMBER(10,0)
- PES_ID NUMBER(3,0)

## Dominios:

- No aplica

## Accesos:

- No aplica

## Triggers:

- No aplica

## Indices:

```sql
CREATE UNIQUE INDEX CZ_DEMXPES_UK ON SPE.CZ_DEMXPES (DEM_ID,PES_ID);
```


## Tablas relacionadas:

- No aplica

## Consultas de poblamiento de datos:

- No aplica