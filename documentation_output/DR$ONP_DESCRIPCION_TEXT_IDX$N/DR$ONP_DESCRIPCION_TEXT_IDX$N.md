# DR$ONP_DESCRIPCION_TEXT_IDX$N

## Resumen del documento:

- **Tabla principal:** SPE.DR$ONP_DESCRIPCION_TEXT_IDX$N
- **Operaciones:** CREATE TABLE
- **Columnas:** 3
- **Triggers:** 0
- **Indexaciones:** 1
- **Inserciones:** 0
- **Tablas relacionadas:** 0

## Columnas tabla principal:

- NLT_DOCID NUMBER(38,0)
- NLT_MARK CHAR(1) NOT NULL ENABLE
- PRIMARY KEY

## Dominios:

- USERS

## Accesos:

- No aplica

## Triggers:

- No aplica

## Indices:

```sql
CREATE UNIQUE INDEX "SPE"."SYS_IOT_TOP_97663" ON "SPE"."DR$ONP_DESCRIPCION_TEXT_IDX$N" ("NLT_DOCID")
PCTFREE 10 INITRANS 2 MAXTRANS 255
STORAGE(INITIAL 65536 NEXT 1048576 MINEXTENTS 1 MAXEXTENTS 2147483645
PCTINCREASE 0 FREELISTS 1 FREELIST GROUPS 1
BUFFER_POOL DEFAULT FLASH_CACHE DEFAULT CELL_FLASH_CACHE DEFAULT)
TABLESPACE "USERS" ;
```


## Tablas relacionadas:

- No aplica

## Consultas de poblamiento de datos:

- No aplica