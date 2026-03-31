#!/usr/bin/env python3
import subprocess
import sys

# Install required libraries
print("Installing PDF libraries...")
subprocess.check_call([sys.executable, "-m", "pip", "install", "pdfplumber", "PyMuPDF", "-q"])

# Now extract the PDF
import pdfplumber

pdf_path = r"c:\Users\Benjamin B C H\Downloads\Invisible-Code_Attack_Detection_Product_Survey_and_Research_Summary.pdf"

try:
    with pdfplumber.open(pdf_path) as pdf:
        print(f"PDF loaded successfully with {len(pdf.pages)} pages\n")
        print("=" * 80)
        print("EXTRACTED TEXT (First 15000 characters)")
        print("=" * 80)
        
        all_text = ""
        for page in pdf.pages:
            all_text += page.extract_text() or ""
        
        # Print first 15000 characters
        output = all_text[:15000]
        print(output)
        print("\n" + "=" * 80)
        print(f"Total characters extracted: {len(all_text)}")
        print(f"Displayed first 15000 characters")
        
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
