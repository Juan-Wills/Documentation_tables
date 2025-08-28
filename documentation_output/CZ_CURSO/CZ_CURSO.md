# CZ_CURSO

## Resumen del documento:

- **Tabla principal:** SPE.CZ_CURSO
- **Operaciones:** CREATE TABLE
- **Columnas:** 15
- **Triggers:** 0
- **Indexaciones:** 1
- **Inserciones:** 0
- **Tablas relacionadas:** 0

## Columnas tabla principal:

- CUR_ID NUMBER(12,0)
- REG_ID NUMBER(2,0)
- CZC_GENERO NUMBER(1,0)
- CZC_EDAD_MIN NUMBER(2,0)
- CZC_EDAD_MAX NUMBER(2,0)
- ESC_ID NUMBER(1,0)
- CZC_LIB_MILITAR NUMBER(1,0)
- PSF_ID NUMBER(1,0)
- ETR_INI NUMBER(1,0)
- ETR_FIN NUMBER(1,0)
- CZC_SISBEN_NIV_INI NUMBER(2,0)
- CZC_SISBEN_NIV_FIN NUMBER(2,0)
- CZC_SISBEN_TIPO NUMBER(1,0)
- CZC_SISBEN_PTJ_INI NUMBER(3,0)
- CZC_SISBEN_PTJ_FIN NUMBER(3,0)

## Dominios:

- No aplica

## Accesos:

- No aplica

## Triggers:

- No aplica

## Indices:

```sql
CREATE UNIQUE INDEX CZC_PK ON SPE.CZ_CURSO (CUR_ID);
```


## Tablas relacionadas:

- No aplica

## Consultas de poblamiento de datos:

- No aplica