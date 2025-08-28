# WS_OFERTA

## Resumen del documento:

- **Tabla principal:** SPE.WS_OFERTA
- **Operaciones:** CREATE TABLE
- **Columnas:** 27
- **Triggers:** 2
- **Indexaciones:** 1
- **Inserciones:** 3
- **Tablas relacionadas:** 0

## Columnas tabla principal:

- IDMENSAJE NUMBER NOT NULL ENABLE
- TIPO_DOCUMENTO VARCHAR2(2) NOT NULL ENABLE
- NUMERO_DOCUMENTO VARCHAR2(20)
- NOMBRES VARCHAR2(70)
- PRIMER_APELLIDO VARCHAR2(50)
- SEGUNDO_APELLIDO VARCHAR2(50)
- GENERO NUMBER(1,0)
- FECHA_NACIMIENTO DATE
- ESTADO_CIVIL VARCHAR2(1)
- LIBRETA_MILITAR NUMBER(1,0)
- ESTRATO NUMBER(1,0)
- PAIS NUMBER(11,0)
- DEPARTAMENTO NUMBER(11,0)
- MUNICIPIO NUMBER(11,0)
- DIRECCION VARCHAR2(200)
- TELEFONO VARCHAR2(20)
- CELULAR VARCHAR2(20)
- CORREO_ELECTRONICO VARCHAR2(50)
- POSICION_FAMILIAR NUMBER(1,0) DEFAULT
- NIVEL_SISBEN NUMBER(1,0)
- PUNTAJE_SISBEN NUMBER(3,0)
- FECHA_EXPIRACION DATE
- MUNICIPIO_SISBEN NUMBER(11,0)
- REGIONAL NUMBER(11,0)
- PROCESADO NUMBER(2,0) DEFAULT
- FECHA_REGISTRO DATE DEFAULT SYSDATE NOT NULL ENABLE
- FECHA_MODIFICACION DATE

## Dominios:

- INDEX_4M
- DATA_4M

## Accesos:

- GRANT SELECT ON "SPE"."WS_OFERTA" TO "CEMATEUS
- GRANT SELECT ON "SPE"."WS_OFERTA" TO "SPEUSERIN
- GRANT SELECT ON "SPE"."WS_OFERTA" TO "DB_APE_DES
- GRANT SELECT ON "SPE"."WS_OFERTA" TO "CONSULTA_APE
- GRANT SELECT ON "SPE"."WS_OFERTA" TO "OTOVIO
- GRANT SELECT ON "SPE"."WS_OFERTA" TO "JMCHAPARRO
- GRANT SELECT ON "SPE"."WS_OFERTA" TO "SPE_EXECUTE
- GRANT SELECT ON "SPE"."WS_OFERTA" TO "LCLAVIJO
- GRANT SELECT ON "SPE"."WS_OFERTA" TO "SPEUSERDG
- GRANT SELECT ON "SPE"."WS_OFERTA" TO "JBLANCO
- GRANT SELECT ON "SPE"."WS_OFERTA" TO "JMENDOZA
- GRANT SELECT ON "SPE"."WS_OFERTA" TO "OADUARTE
- GRANT SELECT ON "SPE"."WS_OFERTA" TO "JASPER_APE

## Triggers:

```sql
CREATE OR REPLACE TRIGGER "SPE"."INSERTAR_WS_OFERTA"
AFTER INSERT ON WS_OFERTA
FOR EACH ROW
DECLARE
v_tdi_id                    tipo_doc_ident.tdi_id%type;
```

```sql
ALTER TRIGGER "SPE"."INSERTAR_WS_OFERTA" DISABLE;
```


## Indices:

```sql
CREATE UNIQUE INDEX "SPE"."WS_OFERTA_PK1" ON "SPE"."WS_OFERTA" ("IDMENSAJE")
PCTFREE 10 INITRANS 2 MAXTRANS 255 COMPUTE STATISTICS
STORAGE(INITIAL 65536 NEXT 4194304 MINEXTENTS 1 MAXEXTENTS 2147483645
PCTINCREASE 0 FREELISTS 1 FREELIST GROUPS 1
BUFFER_POOL DEFAULT FLASH_CACHE DEFAULT CELL_FLASH_CACHE DEFAULT)
TABLESPACE "INDEX_4M" ;
```


## Tablas relacionadas:

- No aplica

## Consultas de poblamiento de datos:

### Inserciones a tabla: OFERTA

```sql
insert into OFERTA (
OFT_ID,
TDI_ID,
OFT_IDENTIFICACION,
OFT_NOMBRES,
OFT_PRIMER_APELLIDO,
OFT_SEGUNDO_APELLIDO,
OFT_GENERO,
OFT_FCH_NACIMIENTO,
ESC_ID,
OFT_LIB_MILITAR,
ETR_ID,
PAI_ID,
DPT_ID,
MPO_ID,
OFT_DIRECCION,
OFT_TEL,
OFT_TEL_CEL,
OFT_CORREO_E,
OFT_TIEMPO_BUSQUEDA,
OFT_PERSONAS_CARGO,
PSF_ID,
OFT_MED_INSCRIPCION,
OFT_AUTORIZACION,
OFT_CLAVE,
OFT_PREGUNTA,
OFT_RESPUESTA,
OFT_SUELDO_ACEPTARIA,
OFT_SISBEN_NIVEL,
OFT_SISBEN_PUNTAJE,
OFT_SISBEN_TIPO,
OFT_SISBEN_FCH_FIN,
OFT_SISBEN_MPO,
REG_ID
) values (
oft_id_seq.nextval,
v_tdi_id,
:new.numero_documento,
upper(:new.nombres),
upper(:new.primer_apellido),
upper(:new.segundo_apellido),
:new.genero,
:new.fecha_nacimiento,
v_esc_id,
:new.libreta_militar,
:new.estrato,
:new.pais,
:new.departamento,
:new.municipio,
substr(upper(:new.direccion),1,100),
:new.telefono,
:new.celular,
:new.correo_electronico,
v_oft_tiempo_busqueda,
v_oft_personas_cargo,
v_psf_id,
v_oft_med_inscripcion,
v_oft_autorizacion,
substr(:new.numero_documento,length(:new.numero_documento)-3,4),
v_oft_pregunta,
v_oft_respuesta,
v_oft_sueldo_aceptaria,
v_nivel_sisben,
v_puntaje_sisben,
v_oft_tipo_sisben,
:new.fecha_expiracion,
v_municipio_sisben,
v_regional
);
```

### Inserciones a tabla: WS_LOG

```sql
insert into WS_LOG (IDMENSAJE, TIPO_MENSAJE, ERR_NUM, ERROR_MSG) values (:new.idmensaje, 'ws_oferta', v_err_num, v_err_msg);
```

```sql
insert into WS_LOG (IDMENSAJE, TIPO_MENSAJE, ERR_NUM, ERROR_MSG) values (:new.idmensaje, 'ws_oferta', v_err_num, v_err_msg);
```
