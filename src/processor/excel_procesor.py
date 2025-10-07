#!/usr/bin/env python3
"""
Excel to Word Documenter
Processes an Excel workbook and creates Word documents for each sheet
following the specified documentation structure.
"""

import openpyxl
from docx import Document
from docx.shared import Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
import os
import re
from pathlib import Path

class ExcelToWordProcessor:
    def __init__(self, excel_file_path, output_directory, create_file):
        self.excel_file_path = excel_file_path
        self.output_directory = Path(output_directory)
        self.create_file = create_file
        self.sheet_names = []
        self.excel_name = ""
    
    def extract_package_name(self, sheet_data):
        """Extract package name from SQL content"""
        content = '\n'.join(sheet_data)
        
        # Look for CREATE OR REPLACE PACKAGE pattern
        package_match = re.search(r'CREATE\s+(?:OR\s+REPLACE\s+)?PACKAGE\s+(?:BODY\s+)?(?:\w+\.)?(\w+)', content, re.IGNORECASE)
        
        if package_match:
            package_name = package_match.group(1)
            # Remove common suffixes like _pkg, _package, etc. if desired
            # For now, keep the full name as extracted
            return package_name
        
        # Fallback: look for package declaration without CREATE
        package_match = re.search(r'PACKAGE\s+(?:BODY\s+)?(?:\w+\.)?(\w+)', content, re.IGNORECASE)
        if package_match:
            return package_match.group(1)
        
        # If no package found, return None to use original sheet name
        return None

    def extract_trigger_name(self, sheet_data):
        """Extract trigger name from SQL content"""
        content = '\n'.join(sheet_data)
        
        # Look for CREATE OR REPLACE TRIGGER pattern with more flexibility
        # Handle quoted schemas and trigger names
        trigger_patterns = [
            r'CREATE\s+(?:OR\s+REPLACE\s+)?TRIGGER\s+(?:"?\w+"?\.)?(?:"?)(\w+)(?:"?)',
            r'TRIGGER\s+(?:"?\w+"?\.)?(?:"?)(\w+)(?:"?)\s+(?:BEFORE|AFTER|INSTEAD)',
        ]
        
        for pattern in trigger_patterns:
            trigger_match = re.search(pattern, content, re.IGNORECASE)
            if trigger_match:
                trigger_name = trigger_match.group(1)
                # Remove quotes if present and clean up
                trigger_name = trigger_name.strip('"').strip()
                return trigger_name
        
        # If no trigger found, return None to use original sheet name
        return None

    def analyze_sql_content(self, content):
        """Analyze SQL content to extract different components"""
        analysis = {
            'ddl_queries': [],
            'tablespaces': [],
            'users': [],
            'triggers': [],
            'indices': [],
            'related_tables': [],
            'insert_queries': [],
            'inserts_by_table': {},
            'main_table': '',
            'columns': [],
            'operation_type': '',
            'table_relationships': []
        }
        
        # Extract DDL queries (CREATE TABLE, ALTER TABLE, etc.)
        ddl_patterns = [
            r'CREATE\s+TABLE[^;]*;?',
            r'ALTER\s+TABLE[^;]*;?',
            r'CREATE\s+INDEX[^;]*;?',
            r'INSERT\s+INTO[^;]*;?'
        ]
        
        content = '\n'.join(content)

        for pattern in ddl_patterns:
            matches = re.findall(pattern, content, re.IGNORECASE | re.DOTALL)
            analysis['ddl_queries'].extend(matches)
        
        # Extract main table name from CREATE TABLE statements - improved pattern
        # Handle both quoted and unquoted table names with schema prefixes
        table_match = re.search(r'CREATE\s+TABLE\s+((?:"[^"]*"\.)?"[^"]*"|\w+(?:\.\w+)?)', content, re.IGNORECASE)
        if table_match:
            table_name = table_match.group(1).strip()
            # Handle schema.table format properly
            if '.' in table_name:
                parts = table_name.split('.')
                if len(parts) == 2:
                    schema = parts[0].strip('"')
                    table = parts[1].strip('"')
                    table_name = f"{schema}.{table}"
            else:
                table_name = table_name.strip('"')
            analysis['main_table'] = table_name
        
        # Extract operation type
        operation_match = re.search(r'(CREATE\s+TABLE|ALTER\s+TABLE|CREATE\s+INDEX|INSERT\s+INTO)', content, re.IGNORECASE)
        if operation_match:
            analysis['operation_type'] = operation_match.group(1).upper()
        else:
            analysis['operation_type'] = 'DDL'
        
        # Extract columns from CREATE TABLE statement
        # Use a more robust approach to handle complex CREATE TABLE statements
        
        # Find the CREATE TABLE statement
        table_match = re.search(r'CREATE\s+TABLE\s+([^(\s]*)\s*\(', content, re.IGNORECASE)
        if table_match:
            # Find the matching closing parenthesis for the column definitions
            start_pos = table_match.end() - 1  # Position of opening parenthesis
            paren_count = 0
            end_pos = start_pos
            
            for i in range(start_pos, len(content)):
                if content[i] == '(':
                    paren_count += 1
                elif content[i] == ')':
                    paren_count -= 1
                    if paren_count == 0:
                        end_pos = i
                        break
            
            if end_pos > start_pos:
                columns_string = content[start_pos+1:end_pos]
                
                # Extract only actual column definitions (before any CONSTRAINT)
                # Split by comma but be careful about commas within constraints
                parts = re.split(r',\s*(?=CONSTRAINT)', columns_string)
                
                for part in parts:
                    part = part.strip()
                    if not part or part.upper().startswith('CONSTRAINT'):
                        continue
                    
                    # Split multiple columns if they exist in one part
                    lines = part.split('\n')
                    for line in lines:
                        line = line.strip()
                        if not line or line.upper().startswith('CONSTRAINT'):
                            continue
                        
                        # Extract column name and data type
                        col_match = re.match(r'(\w+)\s+([A-Z0-9_]+(?:\([^)]*\))?(?:\s+[A-Z\s]+)*)', line, re.IGNORECASE)
                        if col_match:
                            col_name = col_match.group(1)
                            data_type = col_match.group(2).strip()
                            if col_name and data_type:
                                cleaned_col = f"{col_name} {data_type}".strip()
                                analysis['columns'].append(cleaned_col)
    
        # Extract tablespaces
        tablespace_matches = set(re.findall(r'TABLESPACE\s+(["\w]+)', content, re.IGNORECASE))
        analysis['tablespaces'] = [ts.strip('"') for ts in tablespace_matches]

        # Extract users/grants
        grant_matches = re.findall(r'(GRANT\s+.*?TO\s+["\w]+)', content, re.IGNORECASE)
        analysis['users'] = list(set([user.strip('"')+'\n' for user in grant_matches]))
        
        # Extract index creation queries
        index_matches = re.findall(r'CREATE\s+(?:UNIQUE\s+)?INDEX[^;]*;?', content, re.IGNORECASE | re.DOTALL)
        analysis['indices'] = index_matches
        
        # Extract INSERT queries
        insert_matches = re.findall(r'INSERT\s+INTO[^;]*;?', content, re.IGNORECASE | re.DOTALL)
        analysis['insert_queries'] = insert_matches
        
        # Group inserts by table
        for insert in insert_matches:
            table_match = re.search(r'INSERT\s+INTO\s+(["\w\.]+)', insert, re.IGNORECASE)
            if table_match:
                table = table_match.group(1).strip('"')
                if table not in analysis['inserts_by_table']:
                    analysis['inserts_by_table'][table] = []
                analysis['inserts_by_table'][table].append(insert)
        
        # Extract triggers - improved pattern to capture complete trigger definitions
        # This pattern handles CREATE TRIGGER, ALTER TRIGGER, and CREATE OR REPLACE TRIGGER
        trigger_pattern = r'(?:CREATE\s+(?:OR\s+REPLACE\s+)?TRIGGER|ALTER\s+TRIGGER)\s+[^;]*?(?:\s+END\s*;|\s*;|\s*$)'
        trigger_matches = re.findall(trigger_pattern, content, re.IGNORECASE | re.DOTALL)
        
        # Also try a more specific pattern for triggers that might span multiple statements
        if not trigger_matches:
            trigger_pattern_alt = r'CREATE\s+(?:OR\s+REPLACE\s+)?TRIGGER\s+["\w\.]+\s+[^;]*?(?:END\s*;|\s*;|\s*$)'
            trigger_matches = re.findall(trigger_pattern_alt, content, re.IGNORECASE | re.DOTALL)
        
        analysis['triggers'] = [match.strip() for match in trigger_matches if match.strip()]

        # Extract foreign key relationships - improved pattern
        fk_pattern = r'ALTER\s+TABLE\s+("?\w+"?\."?\w+"?)\s+ADD\s+CONSTRAINT\s+"?\w+"?\s+FOREIGN\s+KEY\s+\(("?\w+"?)\)\s+REFERENCES\s+("?\w+"?\."?\w+"?)\s+\(("?\w+"?)\)'
        fk_matches = re.findall(fk_pattern, content, re.IGNORECASE | re.DOTALL)
        
        relationships = {}
        for match in fk_matches:
            main_table = match[0].strip('"')
            main_col = match[1].strip('"')
            ref_table = match[2].strip('"')
            ref_col = match[3].strip('"')
            
            # Create relationship in the format: referenced_table.column => main_table.column
            ref_key = f"{ref_table}.{ref_col}"
            main_key = f"{main_table}.{main_col}"
            relationships[ref_key] = main_key
        
        analysis['related_tables'] = relationships
        return analysis


    def process_excel_workbook(self):
        """Process the entire Excel workbook"""
        try:
            workbook = openpyxl.load_workbook(self.excel_file_path, data_only=True)

            self.sheet_names = workbook.sheetnames

            processed_sheets = 0
            
            for sheet_name in self.sheet_names:
                print(f"Processing sheet: {sheet_name}")
                
                sheet = workbook[sheet_name]
                sheet_data = self.extract_sheet_data(sheet)
                if sheet_data:
                    self.create_documents(sheet_name, sheet_data)
                else:
                    input(f"Data for sheet {sheet_name} couldn't be loaded")
                processed_sheets += 1

        except Exception as e:
            print(f"Error processing Excel file: {e}")
            return False
        
        print(f"\nProcessing complete! Created {processed_sheets} files.")
        return True


    def extract_sheet_data(self, sheet):
        content = []
        for row in sheet.iter_rows(values_only=True):
            # 'row' is a tuple of cell values for the current row
            row_content = []
            error_str = ["#NAME?", "#NUM!"]
            for item in row:
                if item is not None:
                    # Convert to string first, then check for errors
                    cell_text = str(item).strip()
                    if cell_text and not any(error in cell_text for error in error_str):
                        row_content.append(cell_text)
            
            # Join all cells in the row
            if row_content:
                content.append(' '.join(row_content))
        
        return content


    def has_triggers(self, documentation_dir="test_documents"):
        """
        Scans a directory for text files containing the keyword "TRIGGER".
        """
        trigger_files = []
        amount_triggers = []
        
        # Check if the documentation directory exists to prevent errors
        if not os.path.isdir(documentation_dir):
            print(f"Directory not found: {documentation_dir}")
            return {}

        # Use os.walk for robust and efficient directory traversal
        for root, dirs, files in os.walk(documentation_dir):
            for file in files: 
                # Check for .txt
                if file.endswith(".txt"):
                    file_path = os.path.join(root, file)
                    print(f"Processing document: {file}")
                    try:
                        # Open the file and check for the keyword efficiently
                        with open(file_path, 'r', encoding='utf-8') as f:
                            query = f.read().upper()
                            if "TRIGGER" in query:
                                if amount := re.findall(r'(?:CREATE\s+(?:OR\s+REPLACE\s+)?TRIGGER|ALTER\s+TRIGGER)\s+[^;]*?(?:\s+END\s*;|\s*;|\s*$)', query, re.IGNORECASE | re.DOTALL):
                                    amount_triggers.append(len(amount))
                                elif amount := re.findall(r'CREATE\s+(?:OR\s+REPLACE\s+)?TRIGGER\s+["\w\.]+\s+[^;]*?(?:END\s*;|\s*;|\s*$)', query, re.IGNORECASE | re.DOTALL):
                                    amount_triggers.append(len(amount))

                                trigger_files.append(file)

                    except Exception as e:
                        print(f"Error reading file {file_path}: {e}")

        print(f"Total files with triggers {len(trigger_files)}")
        return dict(zip(trigger_files, amount_triggers))
    

    def create_documents(self, sheet_name, sheet_data):
        """
        Create documents given a format and name
        """
        # Ensure output directory exists
        self.output_directory.mkdir(parents=True, exist_ok=True)
        
        # Extract package name from SQL content
        package_name = self.extract_package_name(sheet_data)
        
        # Extract trigger name from SQL content
        trigger_name = self.extract_trigger_name(sheet_data)
        
        # Use trigger name first, then package name, otherwise use sheet name
        if trigger_name:
            file_name = trigger_name
        elif package_name:
            file_name = package_name
        else:
            file_name = sheet_name
        
        if "txt" in self.create_file:
            # Save plain text document
            txt_file = self.output_directory / f"{file_name}.txt"
            with open(txt_file, 'w', encoding='utf-8') as f:
                f.write('\n'.join(sheet_data))
        
        # Create Word document
        if any(word in self.create_file for word in ["docx", "doc"]):
            doc = self.create_word_document(sheet_name, sheet_data)

            # Save the document
            doc_file = self.output_directory / f"{file_name}.docx"
            doc.save(str(doc_file))
            
        # Create Markdown document
        if "md" in self.create_file:
            markdown_content = self.create_markdown_document(sheet_name, sheet_data)
        
            # Save the Markdown document
            md_file = self.output_directory / f"{file_name}.md"
            with open(md_file, 'w', encoding='utf-8') as f:
                f.write(markdown_content)    

    def create_word_document(self, sheet_name, sheet_data):
        """Create a Word document for a sheet"""
        doc = Document()
        
        # Analyze the sheet data
        analysis = self.analyze_sql_content(sheet_data)
        
        # Title
        title = doc.add_heading(sheet_name, 0)
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        # Resumen del documento
        doc.add_heading('Resumen del documento:', level=1)
        doc.add_paragraph(f"Tabla principal: {analysis['main_table'] or 'No identificada'}")
        doc.add_paragraph(f"Operaciones: {analysis['operation_type'] or 'DDL'}")
        doc.add_paragraph(f"Columnas: {len(analysis['columns'])}")
        doc.add_paragraph(f'Triggers: {len(analysis["triggers"])}')
        doc.add_paragraph(f"Indexaciones: {len(analysis['indices'])}")
        doc.add_paragraph(f"Inserciones: {len(analysis['insert_queries'])}")
        doc.add_paragraph(f"Tablas relacionadas: {len(analysis['related_tables'])}")
        
        # Columnas tabla principal
        doc.add_heading('Columnas tabla principal:', level=1)
        if analysis['columns']:
            for col in analysis['columns']:
                doc.add_paragraph(col.strip())
        else:
            doc.add_paragraph("No aplica")
        
        # Dominios
        doc.add_heading('Dominios:', level=1)
        if analysis['tablespaces']:
            for ts in analysis['tablespaces']:
                doc.add_paragraph(ts)
        else:
            doc.add_paragraph("No aplica")
        
        # Accesos
        doc.add_heading('Accesos:', level=1)
        if analysis['users']:
            for user in analysis['users']:
                doc.add_paragraph(user.strip())
        else:
            doc.add_paragraph("No aplica")
        
        # Triggers
        doc.add_heading('Triggers:', level=1)
        if analysis['triggers']:
            for trigger in analysis['triggers']:
                doc.add_paragraph(trigger)
        else:
            doc.add_paragraph("No aplica")
        
        # Indices
        doc.add_heading('Indices:', level=1)
        if analysis['indices']:
            for index in analysis['indices']:
                doc.add_paragraph(index)
        else:
            doc.add_paragraph("No aplica")
        
        # Tablas relacionadas
        doc.add_heading('Tablas relacionadas:', level=1)
        if analysis['related_tables']:
            for related, main in analysis['related_tables'].items():
                doc.add_paragraph(f"{related} => {main}")
        else:
            doc.add_paragraph("No aplica")
        
        # Consultas de poblamiento de datos
        doc.add_heading('Consultas de poblamiento de datos:', level=1)
        if analysis['inserts_by_table']:
            for table, inserts in analysis['inserts_by_table'].items():
                doc.add_paragraph(f"Inserccion a tabla: {table.upper()}:")
                for insert in inserts:
                    doc.add_paragraph(f"   {insert}")
        else:
            doc.add_paragraph("No aplica")
        
        return doc


    def create_markdown_document(self, sheet_name, sheet_data):
        """Create a Markdown document for a sheet"""
        # Analyze the sheet data
        analysis = self.analyze_sql_content(sheet_data)
        
        # Build Markdown content
        markdown_content = []
        
        # Title
        markdown_content.append(f"# {sheet_name}")
        markdown_content.append("")
        
        # Resumen del documento
        markdown_content.append("## Resumen del documento:")
        markdown_content.append("")
        markdown_content.append(f"- **Tabla principal:** {analysis['main_table'] or 'No identificada'}")
        markdown_content.append(f"- **Operaciones:** {analysis['operation_type'] or 'DDL'}")
        markdown_content.append(f"- **Columnas:** {len(analysis['columns'])}")
        markdown_content.append(f"- **Triggers:** {len(analysis['triggers'])}")
        markdown_content.append(f"- **Indexaciones:** {len(analysis['indices'])}")
        markdown_content.append(f"- **Inserciones:** {len(analysis['insert_queries'])}")
        markdown_content.append(f"- **Tablas relacionadas:** {len(analysis['related_tables'])}")
        markdown_content.append("")
        
        # Columnas tabla principal
        markdown_content.append("## Columnas tabla principal:")
        markdown_content.append("")
        if analysis['columns']:
            for col in analysis['columns']:
                markdown_content.append(f"- {col.strip()}")
        else:
            markdown_content.append("- No aplica")
        markdown_content.append("")
        
        # Dominios
        markdown_content.append("## Dominios:")
        markdown_content.append("")
        if analysis['tablespaces']:
            for ts in analysis['tablespaces']:
                markdown_content.append(f"- {ts}")
        else:
            markdown_content.append("- No aplica")
        markdown_content.append("")
        
        # Accesos
        markdown_content.append("## Accesos:")
        markdown_content.append("")
        if analysis['users']:
            for user in analysis['users']:
                markdown_content.append(f"- {user.strip()}")
        else:
            markdown_content.append("- No aplica")
        markdown_content.append("")
        
        # Triggers
        markdown_content.append("## Triggers:")
        markdown_content.append("")
        if analysis['triggers']:
            for trigger in analysis['triggers']:
                # Format trigger with code block for better readability
                markdown_content.append("```sql")
                markdown_content.append(trigger)
                markdown_content.append("```")
                markdown_content.append("")
        else:
            markdown_content.append("- No aplica")
        markdown_content.append("")
        
        # Indices
        markdown_content.append("## Indices:")
        markdown_content.append("")
        if analysis['indices']:
            for index in analysis['indices']:
                markdown_content.append("```sql")
                markdown_content.append(index)
                markdown_content.append("```")
                markdown_content.append("")
        else:
            markdown_content.append("- No aplica")
        markdown_content.append("")
        
        # Tablas relacionadas
        markdown_content.append("## Tablas relacionadas:")
        markdown_content.append("")
        if analysis['related_tables']:
            for related, main in analysis['related_tables'].items():
                markdown_content.append(f"- `{related}` => `{main}`")
        else:
            markdown_content.append("- No aplica")
        markdown_content.append("")
        
        # Consultas de poblamiento de datos
        markdown_content.append("## Consultas de poblamiento de datos:")
        markdown_content.append("")
        if analysis['inserts_by_table']:
            for table, inserts in analysis['inserts_by_table'].items():
                markdown_content.append(f"### Inserciones a tabla: {table.upper()}")
                markdown_content.append("")
                for insert in inserts:
                    markdown_content.append("```sql")
                    markdown_content.append(insert)
                    markdown_content.append("```")
                    markdown_content.append("")
        else:
            markdown_content.append("- No aplica")
        
        return "\n".join(markdown_content)

        
    def process_a_few_sheets(self, sheets, dir= None):
        try:
            if not dir:
                dir = "test_documents"

            dir = Path(dir)

            workbook = openpyxl.load_workbook(self.excel_file_path, data_only=True)
            processed_sheets = 0
                
            for sheet_name in sheets:
                print(f"Processing sheet: {sheet_name}")
                
                sheet = workbook[sheet_name]
                sheet_data = self.extract_sheet_data(sheet)
                
                # Create directory for the sheet
                sheet_dir = dir / sheet_name.strip()
                sheet_dir.mkdir(exist_ok=True)
                
                # Save plain text document
                txt_file = f"{sheet_name}.txt"
                with open(txt_file, 'w', encoding='utf-8') as f:
                    f.write('\n'.join(sheet_data))
                
                # Create Word document
                doc = self.create_word_document(sheet_name, sheet_data)
                
                # Save the document
                doc_file = sheet_dir / f"{sheet_name}.docx"
                doc.save(str(doc_file))
                
                # Create Markdown document
                markdown_content = self.create_markdown_document(sheet_name, sheet_data)
                
                # Save the Markdown document
                md_file = sheet_dir / f"{sheet_name}.md"
                with open(md_file, 'w', encoding='utf-8') as f:
                    f.write(markdown_content)
                
                print(f"Created: {doc_file} and {md_file}")
                processed_sheets += 1
            
            print(f"\nProcessing complete! Created {processed_sheets} directories with documents.")
            return True
            
        except Exception as e:
            print(f"Error processing Excel file: {e}")
            return False
        