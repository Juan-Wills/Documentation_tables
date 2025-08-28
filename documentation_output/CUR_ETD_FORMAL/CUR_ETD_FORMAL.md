# CUR_ETD_FORMAL

## Resumen del documento:

- **Tabla principal:** SPE.CUR_ETD_FORMAL
- **Operaciones:** CREATE TABLE
- **Columnas:** 11
- **Triggers:** 0
- **Indexaciones:** 2
- **Inserciones:** 0
- **Tablas relacionadas:** 0

## Columnas tabla principal:

- CEF_ID NUMBER(12,0)
- CUR_ID NUMBER(12,0)
- TIT_ID NUMBER(5,0)
- CEF_NUM_GRADOS NUMBER(2,0)
- CEF_GRADUADO NUMBER(1,0)
- CEF_FORMACION_SENA NUMBER(1,0)
- FUN_ID NUMBER(5,0)
- CSPE_ID NUMBER(7,0)
- CEF_FCH_REGISTRO DATE
- INS_ID NUMBER(7,0)
- NIA_ID NUMBER(2,0)

## Dominios:

- No aplica

## Accesos:

- No aplica

## Triggers:

- No aplica

## Indices:

```sql
CREATE UNIQUE INDEX CEF_PK ON SPE.CUR_ETD_FORMAL (CEF_ID);
```

```sql
CREATE INDEX CUR_TIT_UK ON SPE.CUR_ETD_FORMAL (CUR_ID,TIT_ID);
```


## Tablas relacionadas:

- No aplica

## Consultas de poblamiento de datos:

- No aplica