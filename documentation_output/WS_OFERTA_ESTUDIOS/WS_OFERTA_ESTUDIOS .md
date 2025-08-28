# WS_OFERTA_ESTUDIOS 

## Resumen del documento:

- **Tabla principal:** SPE.WS_OFERTA_ESTUDIOS
- **Operaciones:** CREATE TABLE
- **Columnas:** 11
- **Triggers:** 2
- **Indexaciones:** 1
- **Inserciones:** 7
- **Tablas relacionadas:** 0

## Columnas tabla principal:

- IDMENSAJE NUMBER NOT NULL ENABLE
- TIPO_DOCUMENTO VARCHAR2(2)
- NUMERO_DOCUMENTO VARCHAR2(20)
- CODIGO_PROGRAMA NUMBER(11,0)
- TIPO_FORMACION NUMBER(1,0)
- CODIGO_CENTRO_FORMACION NUMBER
- FECHA_EXPEDICION DATE
- OCUPACIONES VARCHAR2(100)
- PROCESADO NUMBER(2,0) DEFAULT
- FECHA_REGISTRO DATE DEFAULT SYSDATE NOT NULL ENABLE
- FECHA_MODIFICACION DATE

## Dominios:

- INDEX_4M
- DATA_4M

## Accesos:

- GRANT SELECT ON "SPE"."WS_OFERTA_ESTUDIOS" TO "LCLAVIJO
- GRANT SELECT ON "SPE"."WS_OFERTA_ESTUDIOS" TO "SPEUSERDG
- GRANT SELECT ON "SPE"."WS_OFERTA_ESTUDIOS" TO "CONSULTA_APE
- GRANT SELECT ON "SPE"."WS_OFERTA_ESTUDIOS" TO "JBLANCO
- GRANT SELECT ON "SPE"."WS_OFERTA_ESTUDIOS" TO "SPEUSERIN
- GRANT SELECT ON "SPE"."WS_OFERTA_ESTUDIOS" TO "JMCHAPARRO
- GRANT SELECT ON "SPE"."WS_OFERTA_ESTUDIOS" TO "JMENDOZA
- GRANT SELECT ON "SPE"."WS_OFERTA_ESTUDIOS" TO "OADUARTE
- GRANT SELECT ON "SPE"."WS_OFERTA_ESTUDIOS" TO "JASPER_APE
- GRANT SELECT ON "SPE"."WS_OFERTA_ESTUDIOS" TO "CEMATEUS
- GRANT SELECT ON "SPE"."WS_OFERTA_ESTUDIOS" TO "DB_APE_DES
- GRANT SELECT ON "SPE"."WS_OFERTA_ESTUDIOS" TO "OTOVIO
- GRANT SELECT ON "SPE"."WS_OFERTA_ESTUDIOS" TO "SPE_EXECUTE

## Triggers:

```sql
CREATE OR REPLACE TRIGGER "SPE"."INSERTAR_WS_OFERTA_ESTUDIOS"
AFTER INSERT ON WS_OFERTA_ESTUDIOS
FOR EACH ROW
DECLARE
v_oft_id                    oferta.oft_id%type;
```

```sql
ALTER TRIGGER "SPE"."INSERTAR_WS_OFERTA_ESTUDIOS" ENABLE;
```


## Indices:

```sql
CREATE UNIQUE INDEX "SPE"."WS_OFERTA_ESTUDIOS_PK1" ON "SPE"."WS_OFERTA_ESTUDIOS" ("IDMENSAJE")
PCTFREE 10 INITRANS 2 MAXTRANS 255 COMPUTE STATISTICS
STORAGE(INITIAL 65536 NEXT 4194304 MINEXTENTS 1 MAXEXTENTS 2147483645
PCTINCREASE 0 FREELISTS 1 FREELIST GROUPS 1
BUFFER_POOL DEFAULT FLASH_CACHE DEFAULT CELL_FLASH_CACHE DEFAULT)
TABLESPACE "INDEX_4M" ;
```


## Tablas relacionadas:

- No aplica

## Consultas de poblamiento de datos:

### Inserciones a tabla: OFT_ETD_FORMAL

```sql
insert into OFT_ETD_FORMAL (
OEF_ID,
OEF_ULT_GRADO,
OEF_GRADUADO,
OEF_FCH_FIN,
OFT_ID,
ETF_ID,
OEF_SOPORTE,
OEF_FCH_REGISTRO)
values (
oef_id_seq.nextval,
v_etf_fin,
v_graduado,
:new.fecha_expedicion,
v_oft_id,
v_etf_id,
v_oef_soporte,
sysdate
);
```

### Inserciones a tabla: OFT_PREFERENCIA_OCUP

```sql
insert into OFT_PREFERENCIA_OCUP(
OPO_ID,
OFT_ID,
OPO_PRIORIDAD,
OPO_FCH_REGISTRO,
IND_ID)
values (
opo_id_seq.nextval,
v_oft_id,
v_nro_prefocup,
sysdate,
strIndice
);
```

```sql
insert into OFT_PREFERENCIA_OCUP(
OPO_ID,
OFT_ID,
OPO_PRIORIDAD,
OPO_FCH_REGISTRO,
IND_ID)
values (
opo_id_seq.nextval,
v_oft_id,
v_nro_prefocup,
sysdate,
strIndice
);
```

### Inserciones a tabla: WS_LOG

```sql
insert into WS_LOG (IDMENSAJE, TIPO_MENSAJE, ERR_NUM, ERROR_MSG) values (:new.idmensaje, 'ws_oferta_estudios', v_err_num, v_err_msg);
```

```sql
insert into WS_LOG (IDMENSAJE, TIPO_MENSAJE, ERR_NUM, ERROR_MSG) values (:new.idmensaje, 'ws_oferta_estudios', v_err_num, v_err_msg);
```

```sql
insert into WS_LOG (IDMENSAJE, TIPO_MENSAJE, ERR_NUM, ERROR_MSG) values (:new.idmensaje, 'ws_oferta_estudios', v_err_num, v_err_msg);
```

```sql
insert into WS_LOG (IDMENSAJE, TIPO_MENSAJE, ERR_NUM, ERROR_MSG) values (:new.idmensaje, 'ws_oferta_estudios', v_err_num, v_err_msg);
```
