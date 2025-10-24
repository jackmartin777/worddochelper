import os
from flask import Flask, request, jsonify, send_file, render_template
from werkzeug.utils import secure_filename
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
import tempfile
import re

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['UPLOAD_FOLDER'] = tempfile.gettempdir()

ALLOWED_EXTENSIONS = {'docx'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def parse_formatting_specs(specs):
    """Parse natural language formatting specifications into actionable parameters"""
    specs_lower = specs.lower()
    formatting = {}

    # Font size
    font_match = re.search(r'(\d+)\s*(?:pt|point|pts)', specs_lower)
    if font_match:
        formatting['font_size'] = int(font_match.group(1))

    # Font name
    font_names = ['arial', 'calibri', 'times new roman', 'georgia', 'verdana', 'helvetica', 'courier']
    for font in font_names:
        if font in specs_lower:
            formatting['font_name'] = font.title()
            break

    # Line spacing
    if 'double space' in specs_lower or 'double-space' in specs_lower:
        formatting['line_spacing'] = 2.0
    elif 'single space' in specs_lower or 'single-space' in specs_lower:
        formatting['line_spacing'] = 1.0
    elif '1.5' in specs_lower:
        formatting['line_spacing'] = 1.5

    # Alignment
    if 'center' in specs_lower or 'centered' in specs_lower:
        formatting['alignment'] = WD_ALIGN_PARAGRAPH.CENTER
    elif 'right align' in specs_lower:
        formatting['alignment'] = WD_ALIGN_PARAGRAPH.RIGHT
    elif 'justify' in specs_lower:
        formatting['alignment'] = WD_ALIGN_PARAGRAPH.JUSTIFY
    elif 'left align' in specs_lower:
        formatting['alignment'] = WD_ALIGN_PARAGRAPH.LEFT

    # Bold
    if 'bold' in specs_lower and 'not bold' not in specs_lower and 'no bold' not in specs_lower:
        formatting['bold'] = True

    # Italic
    if 'italic' in specs_lower and 'not italic' not in specs_lower:
        formatting['italic'] = True

    # Margins
    margin_match = re.search(r'(\d+(?:\.\d+)?)\s*(?:inch|inches|in)\s+margin', specs_lower)
    if margin_match:
        formatting['margins'] = float(margin_match.group(1))

    # Heading styles
    if 'heading' in specs_lower or 'title' in specs_lower:
        formatting['apply_headings'] = True

    return formatting

def apply_formatting(doc, formatting):
    """Apply formatting specifications to the document"""

    # Set margins if specified
    if 'margins' in formatting:
        margin_size = Inches(formatting['margins'])
        for section in doc.sections:
            section.top_margin = margin_size
            section.bottom_margin = margin_size
            section.left_margin = margin_size
            section.right_margin = margin_size

    # Apply formatting to all paragraphs
    for paragraph in doc.paragraphs:
        # Line spacing
        if 'line_spacing' in formatting:
            paragraph.paragraph_format.line_spacing = formatting['line_spacing']

        # Alignment
        if 'alignment' in formatting:
            paragraph.alignment = formatting['alignment']

        # Apply formatting to all runs in the paragraph
        for run in paragraph.runs:
            # Font size
            if 'font_size' in formatting:
                run.font.size = Pt(formatting['font_size'])

            # Font name
            if 'font_name' in formatting:
                run.font.name = formatting['font_name']

            # Bold
            if 'bold' in formatting:
                run.font.bold = formatting['bold']

            # Italic
            if 'italic' in formatting:
                run.font.italic = formatting['italic']

    # Apply formatting to tables
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for paragraph in cell.paragraphs:
                    if 'line_spacing' in formatting:
                        paragraph.paragraph_format.line_spacing = formatting['line_spacing']
                    if 'alignment' in formatting:
                        paragraph.alignment = formatting['alignment']

                    for run in paragraph.runs:
                        if 'font_size' in formatting:
                            run.font.size = Pt(formatting['font_size'])
                        if 'font_name' in formatting:
                            run.font.name = formatting['font_name']
                        if 'bold' in formatting:
                            run.font.bold = formatting['bold']
                        if 'italic' in formatting:
                            run.font.italic = formatting['italic']

    return doc

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/format', methods=['POST'])
def format_document():
    try:
        # Check if file was uploaded
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400

        file = request.files['file']
        specs = request.form.get('specs', '')

        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400

        if not allowed_file(file.filename):
            return jsonify({'error': 'Only .docx files are allowed'}), 400

        if not specs:
            return jsonify({'error': 'Please provide formatting specifications'}), 400

        # Save uploaded file
        filename = secure_filename(file.filename)
        input_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(input_path)

        # Load document
        doc = Document(input_path)

        # Parse specifications
        formatting = parse_formatting_specs(specs)

        if not formatting:
            return jsonify({'error': 'Could not understand formatting specifications. Please be more specific.'}), 400

        # Apply formatting
        doc = apply_formatting(doc, formatting)

        # Save formatted document
        output_filename = f"formatted_{filename}"
        output_path = os.path.join(app.config['UPLOAD_FOLDER'], output_filename)
        doc.save(output_path)

        # Clean up input file
        os.remove(input_path)

        return jsonify({
            'success': True,
            'filename': output_filename,
            'applied_formatting': formatting
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/download/<filename>')
def download_file(filename):
    try:
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        return send_file(file_path, as_attachment=True, download_name=filename)
    except Exception as e:
        return jsonify({'error': str(e)}), 404

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
