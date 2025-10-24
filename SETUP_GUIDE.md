# Setup Guide - Word Document Formatter

## The Application Works! ✓

The formatter has been successfully tested and is working perfectly. See the test files generated:
- `test_output_academic.docx` - 12pt Times New Roman, double spaced, 1" margins, justified
- `test_output_modern.docx` - 14pt Arial, single spaced, centered, bold
- `test_output_professional.docx` - 11pt Calibri, 1.5 spacing, left aligned

## Accessing the Web Interface

Since you're getting a 403 error, you're likely running this in a remote/container environment. Here are your options:

### Option 1: Port Forwarding (Recommended if using SSH)

If you're connected via SSH, forward port 5000:

```bash
# On your LOCAL machine, reconnect with:
ssh -L 5000:localhost:5000 user@your-server
```

Then access: `http://localhost:5000`

### Option 2: Use the Command-Line Interface

Run the formatter directly without the web interface:

```bash
python3 test_formatter.py
```

Or format your own documents programmatically:

```python
from app import parse_formatting_specs, apply_formatting
from docx import Document

# Load your document
doc = Document('your_document.docx')

# Define formatting
specs = "12pt Times New Roman, double spaced, 1 inch margins"
formatting = parse_formatting_specs(specs)

# Apply formatting
doc = apply_formatting(doc, formatting)

# Save
doc.save('formatted_document.docx')
```

### Option 3: Run Locally on Your Machine

1. Clone the repository to your LOCAL computer:
```bash
git clone https://github.com/jackmartin777/worddochelper.git
cd worddochelper
```

2. Install and run:
```bash
pip install -r requirements.txt
python app.py
```

3. Access: `http://localhost:5000`

### Option 4: Use a Tunnel Service (Advanced)

If you need to expose the server publicly temporarily:

```bash
# Install and use ngrok, cloudflared, or similar
ngrok http 5000
```

## Quick Test

To verify the formatter works, run:

```bash
python3 test_formatter.py
```

This creates several formatted documents you can examine.

## Starting the Web Server

```bash
python3 app.py
```

The server will start on `0.0.0.0:5000` (accessible from all interfaces).

## Troubleshooting

### 403 Forbidden
- You're likely in a container/remote environment
- Use port forwarding or run locally
- Or use the CLI interface instead

### Cannot connect to server
- Check if the server is running: `ps aux | grep app.py`
- Check the port: `ss -tlnp | grep 5000`
- Restart the server: `python3 app.py`

### Module not found
- Install dependencies: `pip install -r requirements.txt`

## Need Help?

1. Run the test script to verify functionality: `python3 test_formatter.py`
2. Check if you're in a remote environment (container, VM, remote server)
3. Use the appropriate access method based on your environment
