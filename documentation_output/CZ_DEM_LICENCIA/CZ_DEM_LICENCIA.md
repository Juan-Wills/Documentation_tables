# CZ_DEM_LICENCIA

## Resumen del documento:

- **Tabla principal:** SPE.CZ_DEM_LICENCIA
- **Operaciones:** CREATE TABLE
- **Columnas:** 2
- **Triggers:** 0
- **Indexaciones:** 1
- **Inserciones:** 0
- **Tablas relacionadas:** 0

## Columnas tabla principal:

- DEM_ID NUMBER(10,0)
- LIC_ID NUMBER(1,0)

## Dominios:

- No aplica

## Accesos:

- No aplica

## Triggers:

- No aplica

## Indices:

```sql
CREATE UNIQUE INDEX CZ_DEMXLIC_UK ON SPE.CZ_DEM_LICENCIA (DEM_ID,LIC_ID);
```


## Tablas relacionadas:

- No aplica

## Consultas de poblamiento de datos:

- No aplica