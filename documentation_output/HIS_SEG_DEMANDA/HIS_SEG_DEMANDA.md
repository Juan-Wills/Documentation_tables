# HIS_SEG_DEMANDA

## Resumen del documento:

- **Tabla principal:** SPE.HIS_SEG_DEMANDA
- **Operaciones:** CREATE TABLE
- **Columnas:** 6
- **Triggers:** 6
- **Indexaciones:** 2
- **Inserciones:** 5
- **Tablas relacionadas:** 3

## Columnas tabla principal:

- HGD_ID NUMBER(8,0) CONSTRAINT
- DEM_ID NUMBER(9,0) CONSTRAINT
- FSD_ID NUMBER(2,0) CONSTRAINT
- HGD_FCH_REGISTRO DATE CONSTRAINT
- FUN_ID NUMBER(5,0)
- HGD_DESCRIPCION VARCHAR2(300 CHAR)

## Dominios:

- INDEX_8M
- DATA_16M

## Accesos:

- GRANT SELECT ON "SPE"."HIS_SEG_DEMANDA" TO "SPE_EXECUTE
- GRANT SELECT ON "SPE"."HIS_SEG_DEMANDA" TO "JMCHAPARRO
- GRANT SELECT ON "SPE"."HIS_SEG_DEMANDA" TO "JMTORRES
- GRANT SELECT ON "SPE"."HIS_SEG_DEMANDA" TO "SPE_INFO
- GRANT SELECT ON "SPE"."HIS_SEG_DEMANDA" TO "RPA_APE
- GRANT DELETE ON "SPE"."HIS_SEG_DEMANDA" TO "JASPER_APE
- GRANT SELECT ON "SPE"."HIS_SEG_DEMANDA" TO "DB_APE_DES
- GRANT SELECT ON "SPE"."HIS_SEG_DEMANDA" TO "CONSULTAR_TABLAS_SPE
- GRANT SELECT ON "SPE"."HIS_SEG_DEMANDA" TO "SPE_REG
- GRANT SELECT ON "SPE"."HIS_SEG_DEMANDA" TO "SPEUSERDG
- GRANT DEBUG ON "SPE"."HIS_SEG_DEMANDA" TO "JASPER_APE
- GRANT INDEX ON "SPE"."HIS_SEG_DEMANDA" TO "JASPER_APE
- GRANT SELECT ON "SPE"."HIS_SEG_DEMANDA" TO "CONSULTA
- GRANT QUERY REWRITE ON "SPE"."HIS_SEG_DEMANDA" TO "JASPER_APE
- GRANT UPDATE ON "SPE"."HIS_SEG_DEMANDA" TO "JASPER_APE
- GRANT SELECT ON "SPE"."HIS_SEG_DEMANDA" TO "LCLAVIJO
- GRANT SELECT ON "SPE"."HIS_SEG_DEMANDA" TO "CONSULTAS
- GRANT SELECT ON "SPE"."HIS_SEG_DEMANDA" TO "SPE_OPERACION
- GRANT ON COMMIT REFRESH ON "SPE"."HIS_SEG_DEMANDA" TO "JASPER_APE
- GRANT FLASHBACK ON "SPE"."HIS_SEG_DEMANDA" TO "JASPER_APE
- GRANT SELECT ON "SPE"."HIS_SEG_DEMANDA" TO "JASPER_APE
- GRANT SELECT ON "SPE"."HIS_SEG_DEMANDA" TO "SPECTL
- GRANT SELECT ON "SPE"."HIS_SEG_DEMANDA" TO "JBLANCO
- GRANT SELECT ON "SPE"."HIS_SEG_DEMANDA" TO "PCOCAMPO
- GRANT SELECT ON "SPE"."HIS_SEG_DEMANDA" TO "SPEUSERIN
- GRANT SELECT ON "SPE"."HIS_SEG_DEMANDA" TO "JAGARNICA
- GRANT INSERT ON "SPE"."HIS_SEG_DEMANDA" TO "JASPER_APE
- GRANT SELECT ON "SPE"."HIS_SEG_DEMANDA" TO "JMENDOZA
- GRANT SELECT ON "SPE"."HIS_SEG_DEMANDA" TO "OADUARTE
- GRANT ALTER ON "SPE"."HIS_SEG_DEMANDA" TO "JASPER_APE
- GRANT SELECT ON "SPE"."HIS_SEG_DEMANDA" TO "CEMATEUS
- GRANT SELECT ON "SPE"."HIS_SEG_DEMANDA" TO "CONSULTA_APE
- GRANT REFERENCES ON "SPE"."HIS_SEG_DEMANDA" TO "JASPER_APE
- GRANT SELECT ON "SPE"."HIS_SEG_DEMANDA" TO "JHIGUERA

## Triggers:

```sql
CREATE OR REPLACE TRIGGER "SPE"."DWH_AI_SEGU_D_FUN"
AFTER INSERT ON spe.HIS_SEG_DEMANDA
FOR EACH ROW
DECLARE
DWH_SEGU_FUN_ DWH_SEGU_FUN%ROWTYPE;
```

```sql
ALTER TRIGGER "SPE"."DWH_AI_SEGU_D_FUN" ENABLE;
```

```sql
CREATE OR REPLACE TRIGGER "SPE"."INSERTAR_HIS_SEG_DEMANDA_TRG"
AFTER INSERT
ON HIS_SEG_DEMANDA
FOR EACH ROW
DECLARE
v_esd_fin           fuente_seg_demanda.esd_fin%TYPE;
```

```sql
ALTER TRIGGER "SPE"."INSERTAR_HIS_SEG_DEMANDA_TRG" ENABLE;
```

```sql
CREATE OR REPLACE TRIGGER "SPE"."DWH_AI_SEGU_D_MUN"
AFTER INSERT ON SPE.HIS_SEG_DEMANDA
FOR EACH ROW
DECLARE
DWH_SEGU_MUN_ DWH_SEGU_MUN%ROWTYPE;
```

```sql
ALTER TRIGGER "SPE"."DWH_AI_SEGU_D_MUN" ENABLE;
```


## Indices:

```sql
CREATE UNIQUE INDEX "SPE"."HGD_PK" ON "SPE"."HIS_SEG_DEMANDA" ("HGD_ID")
PCTFREE 10 INITRANS 5 MAXTRANS 255 COMPUTE STATISTICS
STORAGE(INITIAL 8388608 NEXT 8388608 MINEXTENTS 1 MAXEXTENTS 2147483645
PCTINCREASE 0 FREELISTS 1 FREELIST GROUPS 1
BUFFER_POOL DEFAULT FLASH_CACHE DEFAULT CELL_FLASH_CACHE DEFAULT)
TABLESPACE "INDEX_8M" ;
```

```sql
CREATE INDEX "SPE"."DEM_HGD_UK" ON "SPE"."HIS_SEG_DEMANDA" ("DEM_ID")
PCTFREE 10 INITRANS 5 MAXTRANS 255 COMPUTE STATISTICS
STORAGE(INITIAL 8388608 NEXT 8388608 MINEXTENTS 1 MAXEXTENTS 2147483645
PCTINCREASE 0 FREELISTS 1 FREELIST GROUPS 1
BUFFER_POOL DEFAULT FLASH_CACHE DEFAULT CELL_FLASH_CACHE DEFAULT)
TABLESPACE "INDEX_8M" ;
```


## Tablas relacionadas:

- `SPE"."DEMANDA.DEM_ID` => `SPE"."HIS_SEG_DEMANDA.DEM_ID`
- `SPE"."FUENTE_SEG_DEMANDA.FSD_ID` => `SPE"."HIS_SEG_DEMANDA.FSD_ID`
- `SPE"."FUNCIONARIO.FUN_ID` => `SPE"."HIS_SEG_DEMANDA.FUN_ID`

## Consultas de poblamiento de datos:

### Inserciones a tabla: DWH_SEGU_FUN

```sql
INSERT INTO DWH_SEGU_FUN VALUES DWH_SEGU_FUN_;
```

### Inserciones a tabla: HIS_SEG_OFERTA

```sql
INSERT INTO his_seg_oferta (
hgo_id            ,
oft_id            ,
fso_id            ,
hgo_fch_registro  ,
fun_id            )
VALUES                (
hgo_id_seq.nextval,                -- Secuencia
c_envio.oft_id    ,                -- Oft_id
c_envio.fso_id    ,                -- Fso_id
sysdate           ,                -- Fecha_registro
c_envio.fun_id_seguimiento);
```

### Inserciones a tabla: OFT_EXPERIENCIA

```sql
INSERT INTO oft_experiencia  (
oex_id                      ,
oex_nombre_empresa          ,
ciiu_id                     ,
oft_id                      ,
ind_id                      ,
oex_funciones_alt           ,
oex_fch_ini                 ,
oex_fch_fin                 ,
oex_soporte                 ,
oex_colocacion_sena         ,
fun_id                      ,
cspe_id                     ,
oex_fch_registro            ,
oex_competencia             )
VALUES              (
oex_id_seq.nextval ,          -- Secuencia
v_razon_social     ,          -- Nombre de la empresa
v_ciiu             ,          -- Actividad económica
c_envio.oft_id     ,          -- Oft_id
v_ind_id           ,          -- Indice
v_funciones_alt    ,          -- Funciones alternas
SYSDATE            ,          -- Fecha de inicio
null               ,          -- Fecha de finalización
1                  ,          -- Soporte: soportado
1                  ,          -- Colocación SENA
c_envio.fun_id_seguimiento,   -- Fun_id
v_cspe             ,          -- Cspe_id
SYSDATE            ,          -- Fecha de registro
null               );
```

### Inserciones a tabla: HIS_SEG_EMPRESA

```sql
INSERT INTO his_seg_empresa (
hge_id                 ,
emp_id                 ,
fse_id                 ,
hge_fch_registro       ,
fun_id                 ,
hge_descripcion  )
VALUES     (
hge_id_seq.nextval     ,    -- Secuencia
v_emp_id               ,    -- emp_id
42                     ,    -- Fuente seguimiento empresa: La empresa acumula el número de faltas para suspensión
SYSDATE                ,    -- Fecha_registro
NULL                   ,    -- Fun_id
'La empresa supera el número máximo de solicitudes permitidas sin un colocado');
```

### Inserciones a tabla: DWH_SEGU_MUN

```sql
INSERT INTO DWH_SEGU_MUN VALUES DWH_SEGU_MUN_;
```
