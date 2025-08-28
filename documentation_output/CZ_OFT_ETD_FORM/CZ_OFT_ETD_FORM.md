# CZ_OFT_ETD_FORM

## Resumen del documento:

- **Tabla principal:** SPE.CZ_OFT_ETD_FORM
- **Operaciones:** CREATE TABLE
- **Columnas:** 8
- **Triggers:** 0
- **Indexaciones:** 1
- **Inserciones:** 0
- **Tablas relacionadas:** 0

## Columnas tabla principal:

- OFT_ID NUMBER(9,0)
- TIT_ID NUMBER(5,0)
- INS_ID NUMBER(7,0)
- COF_ULT_GRADO NUMBER(2,0)
- COF_GRADUADO NUMBER(1,0)
- COF_SOPORTE NUMBER(1,0)
- COF_FORMACION_SENA NUMBER(1,0)
- NIA_ORDEN NUMBER(2,0)

## Dominios:

- No aplica

## Accesos:

- No aplica

## Triggers:

- No aplica

## Indices:

```sql
CREATE INDEX CZ_OFTXTIT_UK ON SPE.CZ_OFT_ETD_FORM (OFT_ID,TIT_ID,INS_ID);
```


## Tablas relacionadas:

- No aplica

## Consultas de poblamiento de datos:

- No aplica