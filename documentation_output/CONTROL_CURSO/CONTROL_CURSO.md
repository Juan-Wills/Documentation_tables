# CONTROL_CURSO

## Resumen del documento:

- **Tabla principal:** SPE.CONTROL_CURSO
- **Operaciones:** CREATE TABLE
- **Columnas:** 11
- **Triggers:** 4
- **Indexaciones:** 1
- **Inserciones:** 2
- **Tablas relacionadas:** 2

## Columnas tabla principal:

- CUR_ID NUMBER(12,0) CONSTRAINT
- CCU_FCH_INSCRIPCION DATE CONSTRAINT
- ECR_ID NUMBER(2,0) CONSTRAINT
- CCU_TOT_INS_CSPE NUMBER(3,0) CONSTRAINT
- CCU_TOT_INS_WEB NUMBER(3,0) CONSTRAINT
- CCU_TOT_INS_IVR NUMBER(3,0) CONSTRAINT
- CCU_TOT_TERMINO NUMBER(3,0) CONSTRAINT
- CCU_TOT_NO_PRESENTO NUMBER(3,0) CONSTRAINT
- CCU_TOT_DESERTO NUMBER(3,0) CONSTRAINT
- CCU_FCH_ULT_INSC DATE
- CCU_FCH_ULT_EST DATE CONSTRAINT

## Dominios:

- INDEX_16M
- DATA_16M

## Accesos:

- GRANT SELECT ON "SPE"."CONTROL_CURSO" TO "JASPER_APE
- GRANT SELECT ON "SPE"."CONTROL_CURSO" TO "SENACTL
- GRANT SELECT ON "SPE"."CONTROL_CURSO" TO "OADUARTE
- GRANT SELECT ON "SPE"."CONTROL_CURSO" TO "SPE_REG
- GRANT SELECT ON "SPE"."CONTROL_CURSO" TO "JAGARNICA
- GRANT SELECT ON "SPE"."CONTROL_CURSO" TO "CONSULTA
- GRANT SELECT ON "SPE"."CONTROL_CURSO" TO "LCLAVIJO
- GRANT SELECT ON "SPE"."CONTROL_CURSO" TO "SPE_EXECUTE
- GRANT SELECT ON "SPE"."CONTROL_CURSO" TO "JBLANCO
- GRANT SELECT ON "SPE"."CONTROL_CURSO" TO "JMENDOZA
- GRANT SELECT ON "SPE"."CONTROL_CURSO" TO "CONSULTAS
- GRANT SELECT ON "SPE"."CONTROL_CURSO" TO "SPECTL
- GRANT SELECT ON "SPE"."CONTROL_CURSO" TO "JHIGUERA
- GRANT UPDATE ON "SPE"."CONTROL_CURSO" TO "SENACTL
- GRANT SELECT ON "SPE"."CONTROL_CURSO" TO "JMTORRES
- GRANT SELECT ON "SPE"."CONTROL_CURSO" TO "CONSULTA_APE
- GRANT SELECT ON "SPE"."CONTROL_CURSO" TO "JMCHAPARRO
- GRANT SELECT ON "SPE"."CONTROL_CURSO" TO "CONSULTAR_TABLAS_SPE
- GRANT SELECT ON "SPE"."CONTROL_CURSO" TO "DB_APE_DES
- GRANT SELECT ON "SPE"."CONTROL_CURSO" TO "CEMATEUS
- GRANT SELECT ON "SPE"."CONTROL_CURSO" TO "SPEUSERIN
- GRANT SELECT ON "SPE"."CONTROL_CURSO" TO "SPE_OPERACION
- GRANT SELECT ON "SPE"."CONTROL_CURSO" TO "OTOVIO
- GRANT SELECT ON "SPE"."CONTROL_CURSO" TO "SPE_INFO
- GRANT SELECT ON "SPE"."CONTROL_CURSO" TO "SPEUSERDG

## Triggers:

```sql
CREATE OR REPLACE TRIGGER "SPE"."INSERTAR_CZ_CUR_CTL_TRG"
AFTER INSERT OR UPDATE OF ECR_ID
ON CONTROL_CURSO
FOR EACH ROW
WHEN ((old.ecr_id IS NULL AND new.ecr_id = 21) OR (old.ecr_id != new.ecr_id)) DECLARE
v_reg_id curso.reg_id%TYPE;
```

```sql
ALTER TRIGGER "SPE"."INSERTAR_CZ_CUR_CTL_TRG" ENABLE;
```

```sql
CREATE OR REPLACE TRIGGER "SPE"."INSERTAR_HIS_EST_CUR_TRG"
AFTER INSERT OR UPDATE OF ECR_ID
ON CONTROL_CURSO
FOR EACH ROW
WHEN (
(old.ECR_ID IS NULL OR old.ECR_ID != new.ECR_ID) AND new.ECR_ID IS NOT NULL
) BEGIN
INSERT INTO his_estado_curso   (
hec_id                  ,
cur_id                  ,
ecr_id                  ,
hec_fch_registro           )
VALUES         (
hec_id_seq.nextval  ,
:new.cur_id     ,
:new.ecr_id     ,
SYSDATE         );
```

```sql
ALTER TRIGGER "SPE"."INSERTAR_HIS_EST_CUR_TRG" ENABLE;
```


## Indices:

```sql
CREATE UNIQUE INDEX "SPE"."CCU_PK" ON "SPE"."CONTROL_CURSO" ("CUR_ID")
PCTFREE 10 INITRANS 5 MAXTRANS 255 COMPUTE STATISTICS
STORAGE(INITIAL 16777216 NEXT 16777216 MINEXTENTS 1 MAXEXTENTS 2147483645
PCTINCREASE 0 FREELISTS 1 FREELIST GROUPS 1
BUFFER_POOL DEFAULT FLASH_CACHE DEFAULT CELL_FLASH_CACHE DEFAULT)
TABLESPACE "INDEX_16M" ;
```


## Tablas relacionadas:

- `SPE"."CURSO.CUR_ID` => `SPE"."CONTROL_CURSO.CUR_ID`
- `SPE"."ESTADO_CURSO.ECR_ID` => `SPE"."CONTROL_CURSO.ECR_ID`

## Consultas de poblamiento de datos:

### Inserciones a tabla: CZ_CURSO

```sql
INSERT INTO cz_curso (
cur_id ,
reg_id ,
czc_genero ,
czc_edad_min ,
czc_edad_max ,
esc_id ,
czc_lib_militar ,
psf_id ,
etr_ini ,
etr_fin ,
czc_sisben_niv_ini ,
czc_sisben_niv_fin ,
czc_sisben_tipo ,
czc_sisben_ptj_ini ,
czc_sisben_ptj_fin )
VALUES (
:new.cur_id ,
v_reg_id ,
v_genero ,
v_edad_min ,
v_edad_max ,
v_esc_id ,
v_lib_militar ,
v_psf_id ,
v_etr_ini ,
v_etr_fin ,
v_sisben_niv_ini ,
v_sisben_niv_fin ,
v_sisben_tipo ,
v_sisben_ptj_ini ,
v_sisben_ptj_fin );
```

### Inserciones a tabla: HIS_ESTADO_CURSO

```sql
INSERT INTO his_estado_curso   (
hec_id                  ,
cur_id                  ,
ecr_id                  ,
hec_fch_registro           )
VALUES         (
hec_id_seq.nextval  ,
:new.cur_id     ,
:new.ecr_id     ,
SYSDATE         );
```
