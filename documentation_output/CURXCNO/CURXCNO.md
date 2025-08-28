# CURXCNO

## Resumen del documento:

- **Tabla principal:** SPE.CURXCNO
- **Operaciones:** CREATE TABLE
- **Columnas:** 7
- **Triggers:** 0
- **Indexaciones:** 2
- **Inserciones:** 0
- **Tablas relacionadas:** 0

## Columnas tabla principal:

- CNC_ID NUMBER(12,0)
- CUR_ID NUMBER(12,0)
- IND_ID NUMBER(9,0)
- CNC_MESES_EXP NUMBER(3,0)
- FUN_ID NUMBER(5,0)
- CSPE_ID NUMBER(7,0)
- CNC_FCH_REGISTRO DATE

## Dominios:

- No aplica

## Accesos:

- No aplica

## Triggers:

- No aplica

## Indices:

```sql
CREATE UNIQUE INDEX CNC_PK ON SPE.CURXCNO (CNC_ID);
```

```sql
CREATE UNIQUE INDEX CURXIND_UK ON SPE.CURXCNO (CUR_ID,IND_ID);
```


## Tablas relacionadas:

- No aplica

## Consultas de poblamiento de datos:

- No aplica