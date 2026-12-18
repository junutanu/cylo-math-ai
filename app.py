from flask import Flask, request, jsonify, send_from_directory
from pathlib import Path
import sympy as sp, re
BASE=Path(__file__).resolve().parent
app=Flask(__name__,static_folder=str(BASE),static_url_path="")
x,y,z,t=sp.symbols("x y z t")
LOCALS={n:getattr(sp,n) for n in ["sin","cos","tan","asin","acos","atan","sinh","cosh","sqrt","log","exp","pi","E","oo","Abs","Matrix","Rational"]}
LOCALS.update({"x":x,"y":y,"z":z,"t":t})
def parse(s):
 s=s.strip().replace("^","**").replace("×","*").replace("÷","/")
 s=re.sub(r"(?<=\\d)(?=[xyz])","*",s)
 return sp.sympify(s,locals=LOCALS)
def solve(q):
 q=q.strip(); low=q.lower()
 if not q: raise ValueError("Type a math question.")
 m=re.search(r"(?:solve\\s+)?(.+?)\\s*=\\s*(.+)",q,re.I)
 if m:
  a,b=parse(m.group(1)),parse(m.group(2)); syms=sorted((a-b).free_symbols,key=lambda s:s.name)
  if not syms:return "Equation check",str(sp.simplify(a-b)==0),"Compare the two sides."
  ans=sp.solve(sp.Eq(a,b),syms[0]);return "Equation solution",sp.pretty(ans),f"Move all terms to one side: {sp.pretty(a-b)} = 0\\nSolve for {syms[0]}: {ans}"
 for prefix,fn,label in [("differentiate ",sp.diff,"Differentiation"),("derivative of ",sp.diff,"Differentiation"),("integrate ",sp.integrate,"Integration"),("integral of ",sp.integrate,"Integration"),("factor ",sp.factor,"Factorization"),("expand ",sp.expand,"Expansion"),("simplify ",sp.simplify,"Simplification")]:
  if low.startswith(prefix):
   e=parse(q[len(prefix):]); sym=sorted(e.free_symbols,key=lambda s:s.name)[0] if e.free_symbols else x
   ans=fn(e,sym) if fn in (sp.diff,sp.integrate) else fn(e)
   suffix=" + C" if fn==sp.integrate else ""
   return label,sp.pretty(ans)+suffix,f"Input: {sp.pretty(e)}\\nResult: {sp.pretty(ans)}{suffix}"
 if low.startswith("limit "):
  m=re.match(r"limit\\s+(.+)\\s+as\\s+([a-z])\\s+approaches\\s+(.+)",q,re.I)
  if not m:raise ValueError("Format: limit expression as x approaches value")
  e=parse(m.group(1));v=sp.Symbol(m.group(2));p=parse(m.group(3));a=sp.limit(e,v,p)
  return "Limit",sp.pretty(a),f"Evaluate as {v} approaches {p}: {a}"
 if low.startswith("eigenvalues of "):
  M=sp.Matrix(parse(q[len("eigenvalues of "):]));a=M.eigenvals()
  return "Eigenvalues",sp.pretty(a),f"Matrix:\\n{sp.pretty(M)}\\nEigenvalues: {a}"
 if low.startswith("determinant of "):
  M=sp.Matrix(parse(q[len("determinant of "):]));a=M.det()
  return "Determinant",str(a),f"det(A) for\\n{sp.pretty(M)}\\n= {a}"
 e=parse(q);a=sp.simplify(e);return "Result",sp.pretty(a),f"Expression: {sp.pretty(e)}\\nSimplified: {sp.pretty(a)}"
@app.get("/")
def home():return send_from_directory(BASE,"index.html")
@app.post("/api/solve")
def api():
 q=request.form.get("question","").strip(); extracted=""; image=request.files.get("image")
 if image and image.filename:
  try:
   from PIL import Image
   import pytesseract,io
   extracted=pytesseract.image_to_string(Image.open(io.BytesIO(image.read())),config="--psm 6").strip()
   if not q:q=extracted
  except Exception as e:return jsonify(error="Image OCR unavailable. Install Tesseract OCR and Pillow, or type the question. "+str(e)),400
 try:
  title,answer,steps=solve(q);return jsonify(title=title,answer=answer,steps=steps,extracted_text=extracted)
 except Exception as e:return jsonify(error="Could not interpret the problem. Rewrite it using clear notation. "+str(e)),400
if __name__=="__main__":app.run(host="127.0.0.1",port=5000,debug=True)
