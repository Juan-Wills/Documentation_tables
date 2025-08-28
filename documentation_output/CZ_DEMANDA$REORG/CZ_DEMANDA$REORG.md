# CZ_DEMANDA$REORG

## Resumen del documento:

- **Tabla principal:** SPE
- **Operaciones:** CREATE TABLE
- **Columnas:** 10
- **Triggers:** 0
- **Indexaciones:** 1
- **Inserciones:** 0
- **Tablas relacionadas:** 0

## Columnas tabla principal:

- DEM_ID NUMBER(10,0)
- REG_ID NUMBER(2,0)
- CNO_ID VARCHAR2(6)
- CDE_MESES_EXP NUMBER(3,0)
- ESC_ID NUMBER(1,0)
- CDE_LIB_MILITAR NUMBER(1,0)
- CDE_DATOS_SOPORTADOS NUMBER(1,0)
- PAI_ID_RESIDENCIA NUMBER(3,0)
- DPT_ID_RESIDENCIA NUMBER(7,0)
- MPO_ID_RESIDENCIA NUMBER(9,0)

## Dominios:

- No aplica

## Accesos:

- No aplica

## Triggers:

- No aplica

## Indices:

```sql
CREATE UNIQUE INDEX "CZD_PK$REORG" ON SPE."CZ_DEMANDA$REORG" (DEM_ID);
```


## Tablas relacionadas:

- No aplica

## Consultas de poblamiento de datos:

- No aplica