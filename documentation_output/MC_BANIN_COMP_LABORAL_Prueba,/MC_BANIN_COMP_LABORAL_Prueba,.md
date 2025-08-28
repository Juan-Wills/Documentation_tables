# MC_BANIN_COMP_LABORAL_Prueba,

## Resumen del documento:

- **Tabla principal:** SPE.MC_BANIN_COMP_LABORAL_Prueba
- **Operaciones:** CREATE TABLE
- **Columnas:** 8
- **Triggers:** 0
- **Indexaciones:** 1
- **Inserciones:** 0
- **Tablas relacionadas:** 0

## Columnas tabla principal:

- MBCL_ID NUMBER NOT NULL ENABLE
- MBCL_CODIGO VARCHAR2(50) NOT NULL ENABLE
- MBCL_COD_VER VARCHAR2(50) NOT NULL ENABLE
- MBCL_NOMBRE VARCHAR2(4000) NOT NULL ENABLE
- MBCL_VERSION NUMBER NOT NULL ENABLE
- MBCL_PERFIL VARCHAR2(4000) NOT NULL ENABLE
- MBCL_FECHA_CREACION DATE NOT NULL ENABLE
- FUN_ID NUMBER NOT NULL ENABLE

## Dominios:

- USERS

## Accesos:

- No aplica

## Triggers:

- No aplica

## Indices:

```sql
CREATE UNIQUE INDEX "SPE"."MBCL_ID_20_PK" ON "SPE"."MC_BANIN_COMP_LABORAL_Prueba" ("MBCL_ID")
PCTFREE 10 INITRANS 2 MAXTRANS 255
TABLESPACE "USERS" ;
```


## Tablas relacionadas:

- No aplica

## Consultas de poblamiento de datos:

- No aplica