# EXPLAINO - PDF Lecture Analyzer

EXPLAINO is a Python application that leverages the Google Gemini AI to analyze PDF lecture slides and convert them into structured, readable markdown format. The application features a Discord-like GUI interface and provides multiple output options for enhanced learning.

## Features

- **PDF Analysis**: Upload PDF lecture slides for AI-powered content extraction
- **Structured Output**: Converts slides to well-formatted markdown with LaTeX equations
- **Content Restructuring**: Improves readability and formatting of extracted content
- **Content Simplification**: Creates simplified sequential lectures with proper equation formatting
- **Discord-like UI**: Dark theme interface with intuitive controls
- **Equation Support**: Properly formats inline (`$...$`) and block (`$$...$$`) LaTeX equations

## Requirements

- Python 3.7+
- Google Gemini API key
- Required Python packages (install via pip):
  - `google-generativeai`
  - `tkinter` (usually comes with Python)

## Installation

1. Clone or download this repository
2. Install the required dependencies:
   ```bash
   pip install google-generativeai
   ```
3. Ensure you have Python and tkinter installed (tkinter is typically included with Python)

## Usage

1. Run the application:
   ```bash
   python retyper.py
   ```

2. Enter your [Google Gemini API key](https://aistudio.google.com/app/apikey) in the API Key field

3. Click "Choose PDF file" to select your lecture slides

4. Optionally select an output directory (defaults to `~/pdf_analyzer_output`)

5. Click "Start Analysis" to process the PDF

6. After analysis, you can further:
   - Click "Restructure" to improve readability of the content
   - Click "Simplify" to create a simplified sequential lecture

## Output

The application generates markdown files with:
- Properly formatted headers and structure
- LaTeX equations using `$` for inline and `$$` for block equations
- Maintained logical flow of ideas
- Academic precision preservation

Files are saved with timestamps in the specified output directory (e.g., `filename_YYYYMMDD_HHMMSS.md`)

## How It Works

EXPLAINO uses the Google Gemini 2.5 Flash model to:
1. Extract text content from PDF slides while maintaining hierarchy
2. Identify and format mathematical equations in LaTeX
3. Preserve the logical flow and connections between concepts
4. Generate well-structured markdown output

## Limitations

- Requires internet connection for API access
- Depends on Google Gemini API usage limits
- May have issues with complex layouts or low-quality PDFs

## License

This project is open source and available under the MIT License.

## Contributing

Feel free to submit issues or pull requests to improve the functionality or user experience of this application.