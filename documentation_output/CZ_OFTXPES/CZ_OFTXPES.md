# CZ_OFTXPES

## Resumen del documento:

- **Tabla principal:** SPE.CZ_OFTXPES
- **Operaciones:** CREATE TABLE
- **Columnas:** 2
- **Triggers:** 0
- **Indexaciones:** 1
- **Inserciones:** 0
- **Tablas relacionadas:** 0

## Columnas tabla principal:

- OFT_ID NUMBER(9,0)
- PES_ID NUMBER(3,0)

## Dominios:

- No aplica

## Accesos:

- No aplica

## Triggers:

- No aplica

## Indices:

```sql
CREATE UNIQUE INDEX CZ_OFTXPES_UK ON SPE.CZ_OFTXPES (OFT_ID,PES_ID);
```


## Tablas relacionadas:

- No aplica

## Consultas de poblamiento de datos:

- No aplica