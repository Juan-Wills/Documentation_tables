# CZ_DEM_IDIOMA

## Resumen del documento:

- **Tabla principal:** SPE.CZ_DEM_IDIOMA
- **Operaciones:** CREATE TABLE
- **Columnas:** 5
- **Triggers:** 0
- **Indexaciones:** 1
- **Inserciones:** 0
- **Tablas relacionadas:** 0

## Columnas tabla principal:

- DEM_ID NUMBER(10,0)
- IDM_ID NUMBER(2,0)
- CDI_LEE NUMBER(1,0)
- CDI_HABLA NUMBER(1,0)
- CDI_ESCRIBE NUMBER(1,0)

## Dominios:

- No aplica

## Accesos:

- No aplica

## Triggers:

- No aplica

## Indices:

```sql
CREATE UNIQUE INDEX CZ_DEMXIDM_UK ON SPE.CZ_DEM_IDIOMA (DEM_ID,IDM_ID);
```


## Tablas relacionadas:

- No aplica

## Consultas de poblamiento de datos:

- No aplica