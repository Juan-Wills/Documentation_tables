# CZ_CUR_IDIOMA

## Resumen del documento:

- **Tabla principal:** SPE.CZ_CUR_IDIOMA
- **Operaciones:** CREATE TABLE
- **Columnas:** 5
- **Triggers:** 0
- **Indexaciones:** 2
- **Inserciones:** 0
- **Tablas relacionadas:** 0

## Columnas tabla principal:

- CUR_ID NUMBER(12,0)
- IDM_ID NUMBER(2,0)
- CCI_LEE NUMBER(1,0)
- CCI_HABLA NUMBER(1,0)
- CCI_ESCRIBE NUMBER(1,0)

## Dominios:

- No aplica

## Accesos:

- No aplica

## Triggers:

- No aplica

## Indices:

```sql
CREATE INDEX CZ_CURID ON SPE.CZ_CUR_IDIOMA (CUR_ID);
```

```sql
CREATE UNIQUE INDEX CZ_CURXIDM_UK ON SPE.CZ_CUR_IDIOMA (CUR_ID,IDM_ID);
```


## Tablas relacionadas:

- No aplica

## Consultas de poblamiento de datos:

- No aplica