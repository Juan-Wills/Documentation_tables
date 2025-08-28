# CUR_INSTRUCTOR_CORREO

## Resumen del documento:

- **Tabla principal:** SPE.CUR_INSTRUCTOR_CORREO
- **Operaciones:** CREATE TABLE
- **Columnas:** 4
- **Triggers:** 0
- **Indexaciones:** 3
- **Inserciones:** 0
- **Tablas relacionadas:** 0

## Columnas tabla principal:

- CIC_ID NUMBER(15,0)
- CUR_ID NUMBER(12,0)
- OFT_ID NUMBER(9,0)
- CIC_CLAVE NUMBER(10,0)

## Dominios:

- No aplica

## Accesos:

- No aplica

## Triggers:

- No aplica

## Indices:

```sql
CREATE UNIQUE INDEX CIC_PK ON SPE.CUR_INSTRUCTOR_CORREO (CIC_ID);
```

```sql
CREATE UNIQUE INDEX CUR_CIC_UK ON SPE.CUR_INSTRUCTOR_CORREO (CUR_ID);
```

```sql
CREATE INDEX OFT_CIC_UK ON SPE.CUR_INSTRUCTOR_CORREO (OFT_ID);
```


## Tablas relacionadas:

- No aplica

## Consultas de poblamiento de datos:

- No aplica