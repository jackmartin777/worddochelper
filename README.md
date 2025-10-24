# Word Document Formatter

An intelligent web application that automatically formats Word documents based on natural language specifications. Simply describe how you want your document formatted, upload it, and get a perfectly formatted document back.

## Features

- **Natural Language Processing**: Describe formatting in plain English
- **Comprehensive Formatting**: Support for fonts, sizes, spacing, alignment, margins, and more
- **Easy Upload/Download**: Simple drag-and-drop interface
- **Instant Processing**: Quick document formatting with visual feedback
- **Smart Parsing**: Understands various formatting instructions

## Supported Formatting Options

- **Font Size**: e.g., "12pt", "14 point", "16pts"
- **Font Name**: Arial, Calibri, Times New Roman, Georgia, Verdana, Helvetica, Courier
- **Line Spacing**: Single space, double space, 1.5 spacing
- **Alignment**: Left, center, right, justify
- **Text Style**: Bold, italic
- **Margins**: Custom margins in inches (e.g., "1 inch margins", "1.5 inch margins")

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Quick Start (Recommended)

Simply run the setup script:
```bash
./setup.sh
```

Then start the application:
```bash
source venv/bin/activate
python app.py
```

Or use the run script that does everything:
```bash
./run.sh
```

Open your browser and navigate to: `http://localhost:5000`

### Manual Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd worddochelper
```

2. Create a virtual environment (recommended):
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the application:
```bash
python app.py
```

5. Open your browser and navigate to:
```
http://localhost:5000
```

## Usage

1. **Describe Your Formatting**: In the text area, describe how you want your document formatted. For example:
   - "12pt Times New Roman, double spaced, with 1 inch margins and justified text"
   - "14pt Arial, single spaced, centered text"
   - "11pt Calibri, 1.5 line spacing, bold text, left aligned"

2. **Upload Your Document**: Click to select or drag a .docx file

3. **Format**: Click the "Format Document" button

4. **Download**: Once processing is complete, click "Download Formatted Document"

## Example Specifications

Here are some example formatting specifications you can use:

- "Make it 12pt Times New Roman, double spaced, 1 inch margins, justified"
- "Format as 14pt Arial, single spaced, centered text"
- "Apply 11pt Calibri, 1.5 line spacing, bold text"
- "Use 13pt Georgia, double spaced, italic, with 1.5 inch margins"

## Technical Stack

- **Backend**: Flask (Python web framework)
- **Document Processing**: python-docx
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Styling**: Custom CSS with gradient design

## File Structure

```
worddochelper/
├── app.py                 # Flask application and formatting logic
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # Main web interface
├── static/
│   ├── style.css         # Styling
│   └── script.js         # Client-side logic
└── README.md             # This file
```

## How It Works

1. **Upload**: User uploads a .docx file and provides formatting specifications
2. **Parse**: Backend parses natural language specifications into formatting parameters
3. **Process**: python-docx applies formatting to all paragraphs, runs, and tables
4. **Download**: Formatted document is saved and made available for download

## Limitations

- Only supports .docx files (Microsoft Word 2007+)
- Maximum file size: 16MB
- Some complex formatting may require specific technical terms

## Development

To run in development mode:

```bash
python app.py
```

The application will start with debug mode enabled on `http://localhost:5000`.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT License - feel free to use this project for personal or commercial purposes.

## Support

If you encounter any issues or have questions, please open an issue on the GitHub repository.