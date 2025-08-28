# SPE.CZ_DEM_ETD_FORM

## Resumen del documento:

- **Tabla principal:** SPE.CZ_DEM_ETD_FORM
- **Operaciones:** CREATE TABLE
- **Columnas:** 7
- **Triggers:** 0
- **Indexaciones:** 2
- **Inserciones:** 0
- **Tablas relacionadas:** 0

## Columnas tabla principal:

- DEM_ID NUMBER(10,0)
- TIT_ID NUMBER(5,0)
- INS_ID NUMBER(7,0)
- CDF_NUM_GRADOS NUMBER(2,0)
- CDF_GRADUADO NUMBER(1,0)
- CDF_FORMACION_SENA NUMBER(1,0)
- NIA_ORDEN NUMBER(2,0)

## Dominios:

- No aplica

## Accesos:

- No aplica

## Triggers:

- No aplica

## Indices:

```sql
CREATE INDEX CZ_DEMXTIT_UK ON SPE.CZ_DEM_ETD_FORM (DEM_ID,TIT_ID,INS_ID);
```

```sql
CREATE INDEX CZ_DEM_ID ON SPE.CZ_DEM_ETD_FORM (DEM_ID);
```


## Tablas relacionadas:

- No aplica

## Consultas de poblamiento de datos:

- No aplica