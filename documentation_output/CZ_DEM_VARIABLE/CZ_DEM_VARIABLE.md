# CZ_DEM_VARIABLE

## Resumen del documento:

- **Tabla principal:** SPE.CZ_DEM_VARIABLE
- **Operaciones:** CREATE TABLE
- **Columnas:** 2
- **Triggers:** 0
- **Indexaciones:** 1
- **Inserciones:** 0
- **Tablas relacionadas:** 0

## Columnas tabla principal:

- DEM_ID NUMBER(10,0)
- VAC_CODIGO VARCHAR2(3)

## Dominios:

- No aplica

## Accesos:

- No aplica

## Triggers:

- No aplica

## Indices:

```sql
CREATE UNIQUE INDEX CZ_DEMXVAR_UK ON SPE.CZ_DEM_VARIABLE (DEM_ID,VAC_CODIGO);
```


## Tablas relacionadas:

- No aplica

## Consultas de poblamiento de datos:

- No aplica