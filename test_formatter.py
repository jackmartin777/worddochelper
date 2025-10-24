#!/usr/bin/env python3
"""
Test script to demonstrate the Word Document Formatter functionality
without needing to access the web interface.
"""

from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
import sys

def create_sample_document():
    """Create a sample Word document for testing"""
    doc = Document()
    doc.add_heading('Sample Document', 0)
    doc.add_paragraph('This is a sample paragraph with some text.')
    doc.add_paragraph('Here is another paragraph to demonstrate formatting.')
    doc.add_paragraph('We can format all of this text automatically!')

    # Add a table
    table = doc.add_table(rows=2, cols=2)
    table.rows[0].cells[0].text = 'Header 1'
    table.rows[0].cells[1].text = 'Header 2'
    table.rows[1].cells[0].text = 'Data 1'
    table.rows[1].cells[1].text = 'Data 2'

    doc.save('test_input.docx')
    print("✓ Created test_input.docx")
    return 'test_input.docx'

def apply_formatting(input_file, output_file, specs):
    """Apply formatting to document based on specifications"""
    from app import parse_formatting_specs, apply_formatting

    print(f"\n📄 Processing: {input_file}")
    print(f"📝 Specifications: {specs}")

    # Load document
    doc = Document(input_file)

    # Parse and apply formatting
    formatting = parse_formatting_specs(specs)
    print(f"\n✓ Parsed formatting options:")
    for key, value in formatting.items():
        print(f"  - {key}: {value}")

    doc = apply_formatting(doc, formatting)

    # Save formatted document
    doc.save(output_file)
    print(f"\n✓ Saved formatted document: {output_file}")

def main():
    print("=" * 60)
    print("Word Document Formatter - Test Demo")
    print("=" * 60)

    # Create sample document
    print("\n1. Creating sample document...")
    input_file = create_sample_document()

    # Test different formatting specifications
    tests = [
        {
            'name': 'Academic Format',
            'specs': '12pt Times New Roman, double spaced, 1 inch margins, justified',
            'output': 'test_output_academic.docx'
        },
        {
            'name': 'Modern Format',
            'specs': '14pt Arial, single spaced, centered text, bold',
            'output': 'test_output_modern.docx'
        },
        {
            'name': 'Professional Format',
            'specs': '11pt Calibri, 1.5 line spacing, left aligned',
            'output': 'test_output_professional.docx'
        }
    ]

    print("\n2. Testing formatting options...\n")
    for i, test in enumerate(tests, 1):
        print(f"\n--- Test {i}: {test['name']} ---")
        try:
            apply_formatting(input_file, test['output'], test['specs'])
            print(f"✓ Test {i} completed successfully!")
        except Exception as e:
            print(f"✗ Test {i} failed: {e}")

    print("\n" + "=" * 60)
    print("All tests completed!")
    print("=" * 60)
    print("\nGenerated files:")
    print("  - test_input.docx (original)")
    print("  - test_output_academic.docx")
    print("  - test_output_modern.docx")
    print("  - test_output_professional.docx")
    print("\nYou can download these files to verify the formatting!")

if __name__ == '__main__':
    main()
