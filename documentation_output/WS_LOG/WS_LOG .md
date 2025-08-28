# WS_LOG 

## Resumen del documento:

- **Tabla principal:** SPE.WS_LOG
- **Operaciones:** CREATE TABLE
- **Columnas:** 4
- **Triggers:** 0
- **Indexaciones:** 0
- **Inserciones:** 0
- **Tablas relacionadas:** 0

## Columnas tabla principal:

- IDMENSAJE NUMBER NOT NULL ENABLE
- TIPO_MENSAJE VARCHAR2(50) NOT NULL ENABLE
- ERROR_MSG VARCHAR2(500) NOT NULL ENABLE
- ERR_NUM NUMBER

## Dominios:

- DATA_1M

## Accesos:

- GRANT SELECT ON "SPE"."WS_LOG" TO "SPEUSERDG
- GRANT SELECT ON "SPE"."WS_LOG" TO "JBLANCO
- GRANT SELECT ON "SPE"."WS_LOG" TO "JMENDOZA
- GRANT SELECT ON "SPE"."WS_LOG" TO "DB_APE_DES
- GRANT SELECT ON "SPE"."WS_LOG" TO "CEMATEUS
- GRANT SELECT ON "SPE"."WS_LOG" TO "JMCHAPARRO
- GRANT SELECT ON "SPE"."WS_LOG" TO "SPEUSERIN
- GRANT SELECT ON "SPE"."WS_LOG" TO "JASPER_APE
- GRANT SELECT ON "SPE"."WS_LOG" TO "OADUARTE
- GRANT SELECT ON "SPE"."WS_LOG" TO "SPE_EXECUTE
- GRANT SELECT ON "SPE"."WS_LOG" TO "LCLAVIJO
- GRANT SELECT ON "SPE"."WS_LOG" TO "OTOVIO
- GRANT SELECT ON "SPE"."WS_LOG" TO "CONSULTA_APE

## Triggers:

- No aplica

## Indices:

- No aplica

## Tablas relacionadas:

- No aplica

## Consultas de poblamiento de datos:

- No aplica