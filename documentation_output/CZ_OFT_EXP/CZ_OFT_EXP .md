# CZ_OFT_EXP 

## Resumen del documento:

- **Tabla principal:** SPE.CZ_OFT_EXP
- **Operaciones:** CREATE TABLE
- **Columnas:** 4
- **Triggers:** 0
- **Indexaciones:** 2
- **Inserciones:** 0
- **Tablas relacionadas:** 0

## Columnas tabla principal:

- OFT_ID NUMBER(9,0)
- CNO_ID VARCHAR2(6)
- COE_MESES NUMBER(5,0)
- COE_MESES_SOP NUMBER(5,0)

## Dominios:

- No aplica

## Accesos:

- No aplica

## Triggers:

- No aplica

## Indices:

```sql
CREATE UNIQUE INDEX CZ_OFTXCNO_UK ON SPE.CZ_OFT_EXP (OFT_ID,CNO_ID);
```

```sql
CREATE INDEX KD_INX_CZ_OFT_EXP ON SPE.CZ_OFT_EXP (OFT_ID);
```


## Tablas relacionadas:

- No aplica

## Consultas de poblamiento de datos:

- No aplica