# DR$CBP_COINCI_BUSQ_TEXT_IDX$K

## Resumen del documento:

- **Tabla principal:** SPE.DR$CBP_COINCI_BUSQ_TEXT_IDX$K
- **Operaciones:** CREATE TABLE
- **Columnas:** 3
- **Triggers:** 0
- **Indexaciones:** 1
- **Inserciones:** 0
- **Tablas relacionadas:** 0

## Columnas tabla principal:

- DOCID NUMBER(38,0)
- TEXTKEY ROWID
- PRIMARY KEY

## Dominios:

- USERS

## Accesos:

- No aplica

## Triggers:

- No aplica

## Indices:

```sql
CREATE UNIQUE INDEX "SPE"."SYS_IOT_TOP_97527" ON "SPE"."DR$CBP_COINCI_BUSQ_TEXT_IDX$K" ("TEXTKEY")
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