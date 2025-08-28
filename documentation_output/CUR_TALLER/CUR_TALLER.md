# CUR_TALLER

## Resumen del documento:

- **Tabla principal:** SPE.CUR_TALLER
- **Operaciones:** CREATE TABLE
- **Columnas:** 3
- **Triggers:** 0
- **Indexaciones:** 2
- **Inserciones:** 0
- **Tablas relacionadas:** 0

## Columnas tabla principal:

- CTA_ID NUMBER(13,0)
- CUR_ID NUMBER(12,0)
- GUT_ID NUMBER(2,0)

## Dominios:

- No aplica

## Accesos:

- No aplica

## Triggers:

- No aplica

## Indices:

```sql
CREATE UNIQUE INDEX CTA_PK ON SPE.CUR_TALLER (CTA_ID);
```

```sql
CREATE UNIQUE INDEX CUR_GUT_UK_UC ON SPE.CUR_TALLER (CUR_ID,GUT_ID);
```


## Tablas relacionadas:

- No aplica

## Consultas de poblamiento de datos:

- No aplica