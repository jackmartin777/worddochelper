let currentFilename = null;

// Update file name display when file is selected
document.getElementById('file').addEventListener('change', function(e) {
    const fileName = e.target.files[0]?.name || 'No file chosen';
    document.querySelector('.file-name').textContent = fileName;
});

// Fill example text into textarea
function fillExample(element) {
    const exampleText = element.querySelector('p').textContent;
    document.getElementById('specs').value = exampleText;

    // Add visual feedback
    element.style.background = '#e8f5e9';
    setTimeout(() => {
        element.style.background = '';
    }, 300);
}

// Handle form submission
document.getElementById('formatForm').addEventListener('submit', async function(e) {
    e.preventDefault();

    const submitBtn = document.getElementById('submitBtn');
    const btnText = submitBtn.querySelector('.btn-text');
    const loader = submitBtn.querySelector('.loader');
    const resultDiv = document.getElementById('result');
    const errorDiv = document.getElementById('error');

    // Hide previous results
    resultDiv.style.display = 'none';
    errorDiv.style.display = 'none';

    // Show loading state
    submitBtn.disabled = true;
    btnText.textContent = 'Processing...';
    loader.style.display = 'inline-block';

    try {
        const formData = new FormData(this);

        const response = await fetch('/format', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (response.ok && data.success) {
            currentFilename = data.filename;

            // Display applied formatting
            const formattingHtml = formatFormattingData(data.applied_formatting);
            document.getElementById('appliedFormatting').innerHTML = formattingHtml;

            // Show success message
            resultDiv.style.display = 'block';

            // Scroll to result
            resultDiv.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
        } else {
            throw new Error(data.error || 'An error occurred');
        }
    } catch (error) {
        document.getElementById('errorText').textContent = error.message;
        errorDiv.style.display = 'block';
        errorDiv.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    } finally {
        // Reset button state
        submitBtn.disabled = false;
        btnText.textContent = 'Format Document';
        loader.style.display = 'none';
    }
});

// Handle download button click
document.getElementById('downloadBtn').addEventListener('click', function() {
    if (currentFilename) {
        window.location.href = `/download/${currentFilename}`;
    }
});

// Format the applied formatting data for display
function formatFormattingData(formatting) {
    if (!formatting || Object.keys(formatting).length === 0) {
        return '<p>No formatting applied</p>';
    }

    let html = '<h4>Applied Formatting:</h4><ul>';

    const formatMap = {
        'font_size': (val) => `Font Size: ${val}pt`,
        'font_name': (val) => `Font: ${val}`,
        'line_spacing': (val) => `Line Spacing: ${val}`,
        'alignment': (val) => `Alignment: ${getAlignmentName(val)}`,
        'bold': (val) => val ? 'Bold: Yes' : 'Bold: No',
        'italic': (val) => val ? 'Italic: Yes' : 'Italic: No',
        'margins': (val) => `Margins: ${val} inches`
    };

    for (const [key, value] of Object.entries(formatting)) {
        if (formatMap[key]) {
            html += `<li>${formatMap[key](value)}</li>`;
        }
    }

    html += '</ul>';
    return html;
}

function getAlignmentName(alignmentValue) {
    const alignments = {
        '0': 'Left',
        '1': 'Center',
        '2': 'Right',
        '3': 'Justify'
    };
    return alignments[alignmentValue] || 'Unknown';
}
