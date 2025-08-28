# CUR_SISBEN_MPO

## Resumen del documento:

- **Tabla principal:** SPE.CUR_SISBEN_MPO
- **Operaciones:** CREATE TABLE
- **Columnas:** 3
- **Triggers:** 0
- **Indexaciones:** 2
- **Inserciones:** 0
- **Tablas relacionadas:** 0

## Columnas tabla principal:

- CSM_ID NUMBER(13,0)
- CUR_ID NUMBER(12,0)
- MPO_ID NUMBER(9,0)

## Dominios:

- No aplica

## Accesos:

- No aplica

## Triggers:

- No aplica

## Indices:

```sql
CREATE UNIQUE INDEX CSM_PK ON SPE.CUR_SISBEN_MPO (CSM_ID);
```

```sql
CREATE UNIQUE INDEX CUR_MPO_UK ON SPE.CUR_SISBEN_MPO (CUR_ID,MPO_ID);
```


## Tablas relacionadas:

- No aplica

## Consultas de poblamiento de datos:

- No aplica