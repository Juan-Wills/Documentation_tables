# CUR_ETD_NO_FORMAL

## Resumen del documento:

- **Tabla principal:** SPE.CUR_ETD_NO_FORMAL
- **Operaciones:** CREATE TABLE
- **Columnas:** 8
- **Triggers:** 0
- **Indexaciones:** 2
- **Inserciones:** 0
- **Tablas relacionadas:** 0

## Columnas tabla principal:

- CNF_ID NUMBER(12,0)
- CUR_ID NUMBER(12,0)
- ENF_ID NUMBER(7,0)
- CNF_TERMINADO NUMBER(1,0)
- CNF_FORMACION_SENA NUMBER(1,0)
- FUN_ID NUMBER(5,0)
- CSPE_ID NUMBER(7,0)
- CNF_FCH_REGISTRO DATE

## Dominios:

- No aplica

## Accesos:

- No aplica

## Triggers:

- No aplica

## Indices:

```sql
CREATE UNIQUE INDEX CNF_PK ON SPE.CUR_ETD_NO_FORMAL (CNF_ID);
```

```sql
CREATE UNIQUE INDEX CUR_ENF_UK ON SPE.CUR_ETD_NO_FORMAL (CUR_ID,ENF_ID);
```


## Tablas relacionadas:

- No aplica

## Consultas de poblamiento de datos:

- No aplica