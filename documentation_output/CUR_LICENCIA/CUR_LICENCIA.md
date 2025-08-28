# CUR_LICENCIA

## Resumen del documento:

- **Tabla principal:** SPE.CUR_LICENCIA
- **Operaciones:** CREATE TABLE
- **Columnas:** 3
- **Triggers:** 0
- **Indexaciones:** 2
- **Inserciones:** 0
- **Tablas relacionadas:** 0

## Columnas tabla principal:

- CUL_ID NUMBER(12,0)
- CUR_ID NUMBER(12,0)
- LIC_ID NUMBER(1,0)

## Dominios:

- No aplica

## Accesos:

- No aplica

## Triggers:

- No aplica

## Indices:

```sql
CREATE UNIQUE INDEX CUL_PK ON SPE.CUR_LICENCIA (CUL_ID);
```

```sql
CREATE UNIQUE INDEX CUR_LIC_UK ON SPE.CUR_LICENCIA (CUR_ID,LIC_ID);
```


## Tablas relacionadas:

- No aplica

## Consultas de poblamiento de datos:

- No aplica