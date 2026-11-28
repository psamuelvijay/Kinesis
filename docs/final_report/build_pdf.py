#!/usr/bin/env python3
"""
Build the LaTeX report and verify all corrections are present.
"""
import subprocess, os, shutil, time, sys, pymupdf

def run(cmd, cwd=None):
    """Run command and return output."""
    print(f"> {cmd}")
    return subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True, text=True)

def main():
    os.chdir(r"d:\Projects\Major Project\docs\final_report")
    
    # 1. Clean build directory
    if os.path.exists("build"):
        shutil.rmtree("build")
    os.makedirs("build")
    
    # 2. Three-pass XeLaTeX
    for i in range(3):
        print(f"\n--- Pass {i+1} ---")
        result = run("xelatex -interaction=nonstopmode -halt-on-error -output-directory=build main.tex")
        if result.returncode != 0:
            print("XeLaTeX errors:")
            for line in result.stderr.split('\n')[:20]:
                if line.strip():
                    print(f"  {line}")
            if "Fatal" in result.stderr:
                sys.exit(1)
    
    # 3. Verify PDF
    pdf_path = r"build\main.pdf"
    if not os.path.exists(pdf_path):
        print("ERROR: PDF not created")
        sys.exit(1)
    
    # 4. Check corrections
    doc = pymupdf.open(pdf_path)
    print(f"\nPDF pages: {len(doc)}")
    
    checks = []
    
    # Abstract: page 7 (index 6)
    if len(doc) > 6:
        text = doc[6].get_text()
        if "many struggle" in text or "struggle with" in text:
            checks.append(("Abstract softened", True))
        elif "consistently fail" in text:
            checks.append(("Abstract softened", False, "still says 'consistently fail'"))
        else:
            checks.append(("Abstract softened", False, "neither phrase found"))
    else:
        checks.append(("Abstract", False, "page not found"))
    
    # Find Figure 8.1 and Table 9.5
    for i in range(len(doc)):
        text = doc[i].get_text()
        if "Figure 8.1" in text:
            # Check if it says "baseline B4" or "Proposed Approach"
            if "baseline B4" in text.lower():
                checks.append(("Figure 8.1", False, "still says 'baseline B4'"))
            elif "Proposed Approach" in text:
                checks.append(("Figure 8.1", True))
            break
    
    # Table 4.2 Step 8
    for i in range(len(doc)):
        text = doc[i].get_text()
        if "Table 4.2" in text:
            if "Step 8" in text or "throttling factor" in text:
                checks.append(("Table 4.2 Step 8", True))
            else:
                checks.append(("Table 4.2 Step 8", False, "not found"))
            break
    
    # Table 9.5 false-hold
    for i in range(len(doc)):
        text = doc[i].get_text()
        if "Table 9.5" in text:
            if "false-hold" in text.lower() or "FH_h" in text:
                checks.append(("Table 9.5 false-hold", True))
            else:
                checks.append(("Table 9.5 false-hold", False, "not found"))
            break
    
    # Summary
    print("\n--- Correction checks ---")
    all_ok = True
    for check in checks:
        if check[1]:
            print(f"✅ {check[0]}")
        else:
            print(f"❌ {check[0]}: {check[2] if len(check) > 2 else 'FAILED'}")
            all_ok = False
    
    if all_ok:
        print(f"\n✅ ALL CORRECTIONS VERIFIED")
        # Copy to Desktop
        desktop = os.path.join(os.path.expanduser("~"), "Desktop")
        dest = os.path.join(desktop, "Kinesis_Capstone1_Final_Corrected.pdf")
        shutil.copy(pdf_path, dest)
        print(f"📄 PDF copied to: {dest}")
    else:
        print(f"\n⚠️ Some corrections missing")

if __name__ == "__main__":
    main()