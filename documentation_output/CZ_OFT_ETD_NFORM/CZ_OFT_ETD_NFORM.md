# CZ_OFT_ETD_NFORM

## Resumen del documento:

- **Tabla principal:** SPE.CZ_OFT_ETD_NFORM
- **Operaciones:** CREATE TABLE
- **Columnas:** 5
- **Triggers:** 0
- **Indexaciones:** 1
- **Inserciones:** 0
- **Tablas relacionadas:** 0

## Columnas tabla principal:

- OFT_ID NUMBER(9,0)
- ENF_ID NUMBER(7,0)
- CON_FORMACION_SENA NUMBER(1,0)
- CON_TERMINO NUMBER(1,0)
- CON_SOPORTE NUMBER(1,0)

## Dominios:

- No aplica

## Accesos:

- No aplica

## Triggers:

- No aplica

## Indices:

```sql
CREATE UNIQUE INDEX CZ_OFTXENF_UK ON SPE.CZ_OFT_ETD_NFORM (OFT_ID,ENF_ID);
```


## Tablas relacionadas:

- No aplica

## Consultas de poblamiento de datos:

- No aplica