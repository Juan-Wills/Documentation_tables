# HIS_CURSO_OFT

## Resumen del documento:

- **Tabla principal:** SPE.HIS_CURSO_OFT
- **Operaciones:** CREATE TABLE
- **Columnas:** 2
- **Triggers:** 0
- **Indexaciones:** 1
- **Inserciones:** 0
- **Tablas relacionadas:** 0

## Columnas tabla principal:

- HCO_ID NUMBER NOT NULL ENABLE
- OFT_ID NUMBER NOT NULL ENABLE

## Dominios:

- USERS

## Accesos:

- GRANT SELECT ON "SPE"."HIS_CURSO_OFT" TO "JMCHAPARRO
- GRANT SELECT ON "SPE"."HIS_CURSO_OFT" TO "DB_APE_DES
- GRANT SELECT ON "SPE"."HIS_CURSO_OFT" TO "JBLANCO
- GRANT SELECT ON "SPE"."HIS_CURSO_OFT" TO "CONSULTA_APE
- GRANT SELECT ON "SPE"."HIS_CURSO_OFT" TO "JMENDOZA
- GRANT SELECT ON "SPE"."HIS_CURSO_OFT" TO "OADUARTE
- GRANT SELECT ON "SPE"."HIS_CURSO_OFT" TO "CEMATEUS
- GRANT SELECT ON "SPE"."HIS_CURSO_OFT" TO "JASPER_APE
- GRANT SELECT ON "SPE"."HIS_CURSO_OFT" TO "SPEUSERDG

## Triggers:

- No aplica

## Indices:

```sql
CREATE UNIQUE INDEX "SPE"."HIS_CURSO_OFT_PK" ON "SPE"."HIS_CURSO_OFT" ("HCO_ID")
PCTFREE 10 INITRANS 2 MAXTRANS 255 COMPUTE STATISTICS
TABLESPACE "USERS" ;
```


## Tablas relacionadas:

- No aplica

## Consultas de poblamiento de datos:

- No aplica