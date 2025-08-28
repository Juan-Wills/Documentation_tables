# CZ_DEMANDA

## Resumen del documento:

- **Tabla principal:** SPE.CZ_DEMANDA
- **Operaciones:** CREATE TABLE
- **Columnas:** 14
- **Triggers:** 0
- **Indexaciones:** 5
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
- ZON_ID_RESIDENCIA NUMBER(12,0)
- BAR_ID_RESIDENCIA NUMBER(6,0)
- IND_ID NUMBER(9,0)
- ADMITE_POSTULACION NUMBER(1,0) DEFAULT

## Dominios:

- No aplica

## Accesos:

- No aplica

## Triggers:

- No aplica

## Indices:

```sql
CREATE INDEX CZD_ADMPOS ON SPE.CZ_DEMANDA (ADMITE_POSTULACION,DEM_ID);
```

```sql
CREATE INDEX CZD_ADMPOS_IDX ON SPE.CZ_DEMANDA (ADMITE_POSTULACION);
```

```sql
CREATE UNIQUE INDEX CZD_DEM_ADM ON SPE.CZ_DEMANDA (DEM_ID,ADMITE_POSTULACION);
```

```sql
CREATE UNIQUE INDEX CZD_PK ON SPE.CZ_DEMANDA (DEM_ID);
```

```sql
CREATE INDEX CZD_REG_ID ON SPE.CZ_DEMANDA (REG_ID);
```


## Tablas relacionadas:

- No aplica

## Consultas de poblamiento de datos:

- No aplica