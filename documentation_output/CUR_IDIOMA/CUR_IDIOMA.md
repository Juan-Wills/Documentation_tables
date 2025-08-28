# CUR_IDIOMA

## Resumen del documento:

- **Tabla principal:** SPE.CUR_IDIOMA
- **Operaciones:** CREATE TABLE
- **Columnas:** 9
- **Triggers:** 0
- **Indexaciones:** 2
- **Inserciones:** 0
- **Tablas relacionadas:** 0

## Columnas tabla principal:

- CUI_ID NUMBER(12,0)
- CUR_ID NUMBER(12,0)
- IDM_ID NUMBER(2,0)
- CUI_LEE NUMBER(1,0)
- CUI_HABLA NUMBER(1,0)
- CUI_ESCRIBE NUMBER(1,0)
- FUN_ID NUMBER(5,0)
- CSPE_ID NUMBER(7,0)
- CUI_FCH_REGISTRO DATE

## Dominios:

- No aplica

## Accesos:

- No aplica

## Triggers:

- No aplica

## Indices:

```sql
CREATE UNIQUE INDEX CUI_PK ON SPE.CUR_IDIOMA (CUI_ID);
```

```sql
CREATE UNIQUE INDEX CUR_IDM_UK ON SPE.CUR_IDIOMA (CUR_ID,IDM_ID);
```


## Tablas relacionadas:

- No aplica

## Consultas de poblamiento de datos:

- No aplica