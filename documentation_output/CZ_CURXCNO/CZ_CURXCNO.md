# CZ_CURXCNO

## Resumen del documento:

- **Tabla principal:** SPE.CZ_CURXCNO
- **Operaciones:** CREATE TABLE
- **Columnas:** 3
- **Triggers:** 0
- **Indexaciones:** 2
- **Inserciones:** 0
- **Tablas relacionadas:** 0

## Columnas tabla principal:

- CUR_ID NUMBER(12,0)
- CNO_ID VARCHAR2(6)
- CCC_MESES_EXP NUMBER(3,0)

## Dominios:

- No aplica

## Accesos:

- No aplica

## Triggers:

- No aplica

## Indices:

```sql
CREATE INDEX CZ_CURXCID ON SPE.CZ_CURXCNO (CUR_ID);
```

```sql
CREATE UNIQUE INDEX CZ_CURXCNO_UK ON SPE.CZ_CURXCNO (CUR_ID,CNO_ID);
```


## Tablas relacionadas:

- No aplica

## Consultas de poblamiento de datos:

- No aplica