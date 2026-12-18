CYLO MATH AI — STARTER PROJECT

Included:
- index.html: responsive website interface
- app.py: Python Flask backend with SymPy symbolic math
- requirements.txt: dependencies

Run locally:
1. Install Python 3.10+
2. Open Terminal in this folder.
3. (Optional) Create environment: python -m venv .venv
4. Activate:
   Mac/Linux: source .venv/bin/activate
   Windows: .venv\\Scripts\\activate
5. Install: pip install -r requirements.txt
6. Run: python app.py
7. Open http://127.0.0.1:5000

Optional photo OCR:
Install Tesseract OCR separately (macOS: brew install tesseract; Windows: install Tesseract and add it to PATH). Pillow and pytesseract are in requirements.
OCR can misread handwritten symbols; verify extracted text.

LIMITATIONS:
This is a starter symbolic solver, not a guarantee of solving every math problem.
It supports selected equations, expressions, differentiation, integration, limits,
factor/expand/simplify, determinants and eigenvalues. More complete IIT-level work,
proofs, geometry diagrams, word problems and robust handwriting recognition need
additional specialized modules and/or a server-side AI math API. Never put API keys
in browser JavaScript; keep secrets on the server.
