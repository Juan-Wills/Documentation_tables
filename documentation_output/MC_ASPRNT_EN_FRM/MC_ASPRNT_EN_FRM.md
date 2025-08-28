# MC_ASPRNT_EN_FRM

## Resumen del documento:

- **Tabla principal:** SPE.MC_ASPRNT_EN_FRM
- **Operaciones:** CREATE TABLE
- **Columnas:** 20
- **Triggers:** 2
- **Indexaciones:** 1
- **Inserciones:** 3
- **Tablas relacionadas:** 2

## Columnas tabla principal:

- ID NUMBER NOT NULL ENABLE
- MC_ASPN_ID NUMBER NOT NULL ENABLE
- TIPO_DOC_EF VARCHAR2(50) NOT NULL ENABLE
- NUM_DOC_EF NUMBER(20,0) NOT NULL ENABLE
- NOMBRES_EF VARCHAR2(70) NOT NULL ENABLE
- PRMR_APLLD_EF VARCHAR2(40) NOT NULL ENABLE
- SGND_APLLD_EF VARCHAR2(40)
- EMAIL_EF VARCHAR2(50) NOT NULL ENABLE
- TEL_CEL_EF VARCHAR2(20)
- PASS_BLCKBRD VARCHAR2(15) NOT NULL ENABLE
- FCH_CREACION DATE NOT NULL ENABLE
- RESULTADO_OBS VARCHAR2(4000)
- MC_JOR_ID NUMBER
- TEL_EF VARCHAR2(25)
- RESULTADO_PRU NUMBER(5,2)
- OBS_FRANJA VARCHAR2(2000)
- FASE NUMBER(2,0)
- RES_PRU_CENTR NUMBER(5,2)
- OBS_PRU_CENTR VARCHAR2(2000)
- RESULTADO_DEF NUMBER(5,2)

## Dominios:

- USERS

## Accesos:

- GRANT QUERY REWRITE ON "SPE"."MC_ASPRNT_EN_FRM" TO "JASPER_APE
- GRANT INSERT ON "SPE"."MC_ASPRNT_EN_FRM" TO "JFMOGOLLON
- GRANT SELECT ON "SPE"."MC_ASPRNT_EN_FRM" TO "JFMOGOLLON
- GRANT FLASHBACK ON "SPE"."MC_ASPRNT_EN_FRM" TO "JFMOGOLLON
- GRANT SELECT ON "SPE"."MC_ASPRNT_EN_FRM" TO "JASPER_APE
- GRANT ALTER ON "SPE"."MC_ASPRNT_EN_FRM" TO "JASPER_APE
- GRANT ALTER ON "SPE"."MC_ASPRNT_EN_FRM" TO "JFMOGOLLON
- GRANT DEBUG ON "SPE"."MC_ASPRNT_EN_FRM" TO "JFMOGOLLON
- GRANT SELECT ON "SPE"."MC_ASPRNT_EN_FRM" TO "JMCHAPARRO
- GRANT ON COMMIT REFRESH ON "SPE"."MC_ASPRNT_EN_FRM" TO "JASPER_APE
- GRANT INSERT ON "SPE"."MC_ASPRNT_EN_FRM" TO "JASPER_APE
- GRANT UPDATE ON "SPE"."MC_ASPRNT_EN_FRM" TO "JFMOGOLLON
- GRANT SELECT ON "SPE"."MC_ASPRNT_EN_FRM" TO "DERINCON
- GRANT INDEX ON "SPE"."MC_ASPRNT_EN_FRM" TO "JFMOGOLLON
- GRANT INDEX ON "SPE"."MC_ASPRNT_EN_FRM" TO "JASPER_APE
- GRANT SELECT ON "SPE"."MC_ASPRNT_EN_FRM" TO "CEMATEUS
- GRANT UPDATE ON "SPE"."MC_ASPRNT_EN_FRM" TO "JASPER_APE
- GRANT DEBUG ON "SPE"."MC_ASPRNT_EN_FRM" TO "JASPER_APE
- GRANT DELETE ON "SPE"."MC_ASPRNT_EN_FRM" TO "JFMOGOLLON
- GRANT QUERY REWRITE ON "SPE"."MC_ASPRNT_EN_FRM" TO "JFMOGOLLON
- GRANT SELECT ON "SPE"."MC_ASPRNT_EN_FRM" TO "JMTORRES
- GRANT REFERENCES ON "SPE"."MC_ASPRNT_EN_FRM" TO "JASPER_APE
- GRANT FLASHBACK ON "SPE"."MC_ASPRNT_EN_FRM" TO "JASPER_APE
- GRANT SELECT ON "SPE"."MC_ASPRNT_EN_FRM" TO "DB_APE_DES
- GRANT ON COMMIT REFRESH ON "SPE"."MC_ASPRNT_EN_FRM" TO "JFMOGOLLON
- GRANT DELETE ON "SPE"."MC_ASPRNT_EN_FRM" TO "JASPER_APE
- GRANT SELECT ON "SPE"."MC_ASPRNT_EN_FRM" TO "CONSULTA_APE
- GRANT REFERENCES ON "SPE"."MC_ASPRNT_EN_FRM" TO "JFMOGOLLON

## Triggers:

```sql
CREATE OR REPLACE TRIGGER "SPE"."LOG_MC_ASPRNT_EN_FRM_TRG" AFTER
INSERT OR UPDATE OR DELETE ON mc_asprnt_en_frm
FOR EACH ROW
BEGIN
IF inserting THEN
INSERT INTO log_mc_asprnt_en_frm (
log_mc_asprnt_en_frm_id,
id,
mc_aspn_id,
tipo_doc_ef,
num_doc_ef,
nombres_ef,
prmr_aplld_ef,
sgnd_aplld_ef,
email_ef,
tel_cel_ef,
pass_blckbrd,
fch_creacion,
resultado_obs,
mc_jor_id,
tel_ef,
accion,
fecha_accion,
fase,
RESULTADO_PRU,
OBS_FRANJA,
RES_PRU_CENTR,
OBS_PRU_CENTR
) VALUES (
log_mc_asprnt_en_frm_id_seq.NEXTVAL,
:new.id,
:new.mc_aspn_id,
:new.tipo_doc_ef,
:new.num_doc_ef,
:new.nombres_ef,
:new.prmr_aplld_ef,
:new.sgnd_aplld_ef,
:new.email_ef,
:new.tel_cel_ef,
:new.pass_blckbrd,
:new.fch_creacion,
:new.resultado_obs,
:new.mc_jor_id,
:new.tel_ef,
'Insertado',
SYSDATE,
:new.fase,
:new.RESULTADO_PRU,
:new.OBS_FRANJA,
:new.RES_PRU_CENTR,
:new.OBS_PRU_CENTR
);
```

```sql
ALTER TRIGGER "SPE"."LOG_MC_ASPRNT_EN_FRM_TRG" ENABLE;
```


## Indices:

```sql
CREATE UNIQUE INDEX "SPE"."MC_ASPRNT_EN_FRM_PK" ON "SPE"."MC_ASPRNT_EN_FRM" ("ID")
PCTFREE 10 INITRANS 2 MAXTRANS 255 COMPUTE STATISTICS
STORAGE(INITIAL 65536 NEXT 1048576 MINEXTENTS 1 MAXEXTENTS 2147483645
PCTINCREASE 0 FREELISTS 1 FREELIST GROUPS 1
BUFFER_POOL DEFAULT FLASH_CACHE DEFAULT CELL_FLASH_CACHE DEFAULT)
TABLESPACE "USERS" ;
```


## Tablas relacionadas:

- `SPE"."MC_ASPIRACION.ID` => `SPE"."MC_ASPRNT_EN_FRM.MC_ASPN_ID`
- `SPE"."MC_JORNADA.ID` => `SPE"."MC_ASPRNT_EN_FRM.MC_JOR_ID`

## Consultas de poblamiento de datos:

### Inserciones a tabla: LOG_MC_ASPRNT_EN_FRM

```sql
INSERT INTO log_mc_asprnt_en_frm (
log_mc_asprnt_en_frm_id,
id,
mc_aspn_id,
tipo_doc_ef,
num_doc_ef,
nombres_ef,
prmr_aplld_ef,
sgnd_aplld_ef,
email_ef,
tel_cel_ef,
pass_blckbrd,
fch_creacion,
resultado_obs,
mc_jor_id,
tel_ef,
accion,
fecha_accion,
fase,
RESULTADO_PRU,
OBS_FRANJA,
RES_PRU_CENTR,
OBS_PRU_CENTR
) VALUES (
log_mc_asprnt_en_frm_id_seq.NEXTVAL,
:new.id,
:new.mc_aspn_id,
:new.tipo_doc_ef,
:new.num_doc_ef,
:new.nombres_ef,
:new.prmr_aplld_ef,
:new.sgnd_aplld_ef,
:new.email_ef,
:new.tel_cel_ef,
:new.pass_blckbrd,
:new.fch_creacion,
:new.resultado_obs,
:new.mc_jor_id,
:new.tel_ef,
'Insertado',
SYSDATE,
:new.fase,
:new.RESULTADO_PRU,
:new.OBS_FRANJA,
:new.RES_PRU_CENTR,
:new.OBS_PRU_CENTR
);
```

```sql
INSERT INTO log_mc_asprnt_en_frm (
log_mc_asprnt_en_frm_id,
id,
mc_aspn_id,
tipo_doc_ef,
num_doc_ef,
nombres_ef,
prmr_aplld_ef,
sgnd_aplld_ef,
email_ef,
tel_cel_ef,
pass_blckbrd,
fch_creacion,
resultado_obs,
mc_jor_id,
tel_ef,
accion,
fecha_accion,
fase,
RESULTADO_PRU,
OBS_FRANJA,
RES_PRU_CENTR,
OBS_PRU_CENTR
) VALUES (
log_mc_asprnt_en_frm_id_seq.NEXTVAL,
:new.id,
:new.mc_aspn_id,
:new.tipo_doc_ef,
:new.num_doc_ef,
:new.nombres_ef,
:new.prmr_aplld_ef,
:new.sgnd_aplld_ef,
:new.email_ef,
:new.tel_cel_ef,
:new.pass_blckbrd,
:new.fch_creacion,
:new.resultado_obs,
:new.mc_jor_id,
:new.tel_ef,
'Actualizado',
SYSDATE,
:new.fase,
:new.RESULTADO_PRU,
:new.OBS_FRANJA,
:new.RES_PRU_CENTR,
:new.OBS_PRU_CENTR
);
```

```sql
INSERT INTO log_mc_asprnt_en_frm (
log_mc_asprnt_en_frm_id,
id,
mc_aspn_id,
tipo_doc_ef,
num_doc_ef,
nombres_ef,
prmr_aplld_ef,
sgnd_aplld_ef,
email_ef,
tel_cel_ef,
pass_blckbrd,
fch_creacion,
resultado_obs,
mc_jor_id,
tel_ef,
accion,
fecha_accion,
fase,
RESULTADO_PRU,
OBS_FRANJA,
RES_PRU_CENTR,
OBS_PRU_CENTR
) VALUES (
log_mc_asprnt_en_frm_id_seq.NEXTVAL,
:old.id,
:old.mc_aspn_id,
:old.tipo_doc_ef,
:old.num_doc_ef,
:old.nombres_ef,
:old.prmr_aplld_ef,
:old.sgnd_aplld_ef,
:old.email_ef,
:old.tel_cel_ef,
:old.pass_blckbrd,
:old.fch_creacion,
:old.resultado_obs,
:old.mc_jor_id,
:old.tel_ef,
'Eliminado',
SYSDATE,
:old.fase,
:old.RESULTADO_PRU,
:old.OBS_FRANJA,
:old.RES_PRU_CENTR,
:old.OBS_PRU_CENTR
);
```
