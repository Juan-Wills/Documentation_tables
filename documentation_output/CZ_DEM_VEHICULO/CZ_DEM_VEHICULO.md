# CZ_DEM_VEHICULO

## Resumen del documento:

- **Tabla principal:** SPE.CZ_DEM_VEHICULO
- **Operaciones:** CREATE TABLE
- **Columnas:** 2
- **Triggers:** 0
- **Indexaciones:** 1
- **Inserciones:** 0
- **Tablas relacionadas:** 0

## Columnas tabla principal:

- DEM_ID NUMBER(10,0)
- VEH_ID NUMBER(2,0)

## Dominios:

- No aplica

## Accesos:

- No aplica

## Triggers:

- No aplica

## Indices:

```sql
CREATE UNIQUE INDEX CZ_DEMXVEH_UK ON SPE.CZ_DEM_VEHICULO (DEM_ID,VEH_ID);
```


## Tablas relacionadas:

- No aplica

## Consultas de poblamiento de datos:

- No aplica