#!/usr/bin/env python3
"""
Process Disparadores.xlsx to generate TXT files for each sheet
Saves the TXT files in data/txt/Triggers directory with trigger names as filenames
"""

import os
from pathlib import Path
from processor.excel_procesor import ExcelToWordProcessor

def main():
    # Define paths
    project_root = Path(__file__).parent.parent
    excel_file = project_root / "data" / "excel" / "Disparadores.xlsx"
    output_dir = project_root / "data" / "txt" / "Triggers"
    
    # Check if Excel file exists
    if not excel_file.exists():
        print(f"Error: Excel file not found at {excel_file}")
        return False
    
    print(f"Processing Excel file: {excel_file}")
    print(f"Output directory: {output_dir}")
    
    # Create processor instance (only create txt files)
    processor = ExcelToWordProcessor(
        excel_file_path=str(excel_file),
        output_directory=str(output_dir),
        create_file="txt"  # Only create txt files
    )
    
    # Process the workbook
    success = processor.process_excel_workbook()
    
    if success:
        print("\n✅ Successfully processed Disparadores.xlsx")
        print(f"TXT files saved to: {output_dir}")
        
        # List the generated files
        if output_dir.exists():
            txt_files = list(output_dir.glob("*.txt"))
            print(f"\nGenerated {len(txt_files)} TXT files:")
            for txt_file in sorted(txt_files):
                print(f"  - {txt_file.name}")
    else:
        print("\n❌ Failed to process Disparadores.xlsx")
    
    return success

if __name__ == "__main__":
    main()