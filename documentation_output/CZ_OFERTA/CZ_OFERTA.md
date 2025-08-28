# CZ_OFERTA

## Resumen del documento:

- **Tabla principal:** SPE.CZ_OFERTA
- **Operaciones:** CREATE TABLE
- **Columnas:** 19
- **Triggers:** 0
- **Indexaciones:** 1
- **Inserciones:** 0
- **Tablas relacionadas:** 0

## Columnas tabla principal:

- OFT_ID NUMBER(9,0)
- REG_ID NUMBER(2,0)
- COF_GENERO NUMBER(1,0)
- ESC_ID NUMBER(1,0)
- COF_FCH_NACIMIENTO DATE
- COF_LIB_MILITAR NUMBER(1,0)
- ETR_ID NUMBER(1,0)
- PSF_ID NUMBER(1,0)
- COF_SISBEN_NIVEL NUMBER(2,0)
- COF_SISBEN_PUNTAJE NUMBER(3,0)
- COF_SISBEN_TIPO NUMBER(1,0)
- COF_SISBEN_FCH_FIN DATE
- COF_SISBEN_MPO NUMBER(9,0)
- PAI_ID_RESIDENCIA NUMBER(3,0)
- DPT_ID_RESIDENCIA NUMBER(7,0)
- MPO_ID_RESIDENCIA NUMBER(9,0)
- OFT_AUTORIZA VARCHAR2(1)
- ZON_ID_RESIDENCIA NUMBER(12,0)
- BAR_ID_RESIDENCIA NUMBER(6,0)

## Dominios:

- No aplica

## Accesos:

- No aplica

## Triggers:

- No aplica

## Indices:

```sql
CREATE UNIQUE INDEX CZO_PK ON SPE.CZ_OFERTA (OFT_ID);
```


## Tablas relacionadas:

- No aplica

## Consultas de poblamiento de datos:

- No aplica