import os
from processor.excel_procesor import ExcelToWordProcessor

def process_sheet_tables():
    """Function to process sheet table"""
    excel_file = "Tablas BD.xlsx"
    output_dir = os.getenv("TXT_FILES_PATH")

    if excel_file is not None:
        if not os.path.exists(excel_file):
            print(f"Error: Excel file '{excel_file}' not found!")
            return
    else:
        print(f"Error: Path to file '{excel_file}' doesn't exist!")
        return
    
    processor = ExcelToWordProcessor(excel_file, output_dir, ["txt"])
    success = processor.process_excel_workbook()
    
    if success:
        print(f"\nAll documents have been saved to the '{output_dir}' directory.")
    else:
        print("\nProcessing failed. Please check the error messages above.")

if __name__ == "__main__":
    process_sheet_tables()