# CURXPES

## Resumen del documento:

- **Tabla principal:** SPE.CURXPES
- **Operaciones:** CREATE TABLE
- **Columnas:** 6
- **Triggers:** 0
- **Indexaciones:** 2
- **Inserciones:** 0
- **Tablas relacionadas:** 0

## Columnas tabla principal:

- CPE_ID NUMBER(12,0)
- CUR_ID NUMBER(12,0)
- PES_ID NUMBER(3,0)
- FUN_ID NUMBER(5,0)
- CSPE_ID NUMBER(7,0)
- CPE_FCH_REGISTRO DATE

## Dominios:

- No aplica

## Accesos:

- No aplica

## Triggers:

- No aplica

## Indices:

```sql
CREATE UNIQUE INDEX CPE_PK ON SPE.CURXPES (CPE_ID);
```

```sql
CREATE UNIQUE INDEX CURXPES_UK ON SPE.CURXPES (CUR_ID,PES_ID);
```


## Tablas relacionadas:

- No aplica

## Consultas de poblamiento de datos:

- No aplica