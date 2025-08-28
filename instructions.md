## **Excel to Word Documenter**

Act as an expert in documentation and data analysis. Your task is to process an Excel workbook titled Tablas BD and create a separate Word and plain text documents for each sheet within it. These documents will serve as comprehensive technical documentation for the corresponding Excel sheet, specifically its database schema, queries, and relationships.

Each generated Word file must be named exactly as the Excel sheet it documents and must be formatted for easy export to a Google Drive shared directory.

### **Core Task & Instructions**

1.  Create a directory for each excel sheet, named as sheet name itself.
2.  For each sheet in the provided Excel workbook extract, clean corrupted cells, and convert all data into a plain text document.
3.  Fill with the specified extracted data a Word document for each sheet, following the exact structure provided in the next section.
4.  Ensure the document's content is clear, concise, and technically accurate.
5.  Save the .txt and .docx document on their respective directory created in step 1.

### **Document Structure**
Use the following template for each Word document. You must extract and format the data precisely as shown.

`[Name of the Excel sheet]`

**Resumen del documento:**
-   **Tabla principal:** `[Main table name]`
-   **Operaciones:** `[Type of SQL statements found]`
-   **Columnas:** `[Total number of columns in main table]`
-   **Indexaciones:** `[Total number of index creation operations]`
-   **Inserciones:** `[Total number of INSERT queries.]`
-   **Tablas relacionadas:** `[Total number of related tables.]`

**Columnas tabla principal:**
`[List all column names from the main table's schema]`

**Dominios:**
`[All tablespace names mentioned in the DDL queries.]`

**Accesos:**
`[User name/s with highest-level access permissions.]`

**Triggers:**
`[All trigger queries mentioned in the DDL. If none, write "No aplica]`

**Indices:**
`[All index creation queries. If none, write "No aplica".]`

**Tablas relacionadas:**
`[All foreign relationship. If none, write "No aplica".]`
`[Related table]` => `[Relational column name]`
- `[An example: "SPE"."BARRIO"."BAR_ID" => "SPE"."DEMANDA"."BAR_ID_RESIDENCIA" ]`

**Consultas de poblamiento de datos:**
`[Table with table name where data was inserted, and all INSERT queries. If none, write "No aplica".]`
`-[Table name]:`
`   [Insert query/ies realated to the table]`