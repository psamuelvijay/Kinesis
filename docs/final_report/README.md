# Kinesis Capstone-I Final Report

**A Fraud-Resistant, Self-Sustaining Move-to-Earn Platform: Design Phase**

---

## 📄 Document Information

- **Title**: Kinesis: A Fraud-Resistant, Self-Sustaining Move-to-Earn Platform
- **Document Type**: B.Tech Capstone-I Final Report
- **Institution**: Mahatma Gandhi Institute of Technology (Autonomous), Hyderabad
- **Academic Year**: 2025–2026
- **Submission Date**: January 2026
- **Pages**: 88 (including front matter, 10 chapters, references)

---

## 📥 Download PDF

**[→ Download Final Report PDF (build/main.pdf)](build/main.pdf)**

---

## 🏗️ Building from Source

### Requirements

- **XeLaTeX** (required by MVSR template) – Install via [MiKTeX](https://miktex.org/) (Windows) or [TeX Live](https://www.tug.org/texlive/) (Linux/macOS)
- **latexmk** – Automated build tool (included in MiKTeX/TeX Live)

### Build Command

```bash
# From this directory (docs/final_report/)
latexmk -xelatex -interaction=nonstopmode -halt-on-error -outdir=build main.tex
```

### Output

- **PDF**: `build/main.pdf` (88 pages, ~395 KB)
- Intermediate files (`.aux`, `.log`, `.xdv`, etc.) are generated in `build/` and ignored by `.gitignore`

### Clean Build

```bash
# Remove all build artifacts
latexmk -C -outdir=build

# Then rebuild
latexmk -xelatex -interaction=nonstopmode -halt-on-error -outdir=build main.tex
```

---

## 📂 File Structure

```
final_report/
├── README.md               # This file
├── main.tex                # Main document (preamble, structure, \input all parts)
├── config.tex              # Project metadata (title, students, guide, HOD, year)
├── preamble_extra.tex      # TikZ styles, colors, extra packages
├── .latexmkrc              # Build config (selects XeLaTeX, sets output dir)
├── frontmatter/            # Front matter sections
│   ├── title.tex           # Title page
│   ├── certificate.tex     # Guide/HOD certificate
│   ├── declaration.tex     # Student declaration
│   ├── acknowledgement.tex # Acknowledgments
│   ├── vision_mission.tex  # College vision & mission
│   ├── course_objectives.tex # Course objectives
│   ├── abstract.tex        # Project abstract
│   └── abbreviations.tex   # List of abbreviations
├── chapters/               # Main content (10 chapters)
│   ├── chapter01_introduction.tex
│   ├── chapter02_problem_motivation.tex
│   ├── chapter03_literature_survey.tex
│   ├── chapter04_gap_proposed_system.tex
│   ├── chapter05_system_design.tex
│   ├── chapter06_technology_stack.tex
│   ├── chapter07_token_economics.tex
│   ├── chapter08_fraud_detection.tex
│   ├── chapter09_data_evaluation.tex
│   └── chapter10_conclusion.tex
├── figures/                # TikZ figures (one .tex per figure)
│   ├── fig_architecture.tex      # Four-layer architecture
│   ├── fig_contracts.tex         # Smart contract interaction
│   ├── fig_dataflow.tex          # Data flow across layers
│   ├── fig_erc4337.tex           # ERC-4337 Paymaster flow
│   ├── fig_evaldesign.tex        # Evaluation design
│   ├── fig_fabric.tex            # Hyperledger Fabric topology
│   ├── fig_fraud_pipeline.tex    # Fraud detection pipeline
│   ├── fig_gap.tex               # Research gap
│   ├── fig_sequence.tex          # System workflow sequence
│   ├── fig_tokenflow.tex         # Token economics flow
│   └── fig_vrf.tex               # Chainlink VRF sequence
├── images/                 # Raster images
│   └── MVSR_logo.jpg       # College logo (used on title page)
├── references.tex          # Bibliography (inline \bibitem entries, IEEE style)
└── build/                  # Build output (generated, most files ignored)
    └── main.pdf            # Final PDF (kept in repo)
```

---

## 🎓 Report Structure

### Front Matter (~11 pages)
- Title page with college logo
- Guide and HOD certificates
- Student declaration
- Acknowledgments
- College vision & mission
- Course objectives
- Abstract
- Table of contents, list of tables, list of figures
- List of abbreviations

### Main Content (10 chapters, ~71 pages)

| Chapter | Title | Pages |
|---------|-------|-------|
| 1 | Introduction | 3 |
| 2 | Problem Statement and Motivation | 3 |
| 3 | Literature Survey | 4 |
| 4 | Research Gap and Proposed System | 3 |
| 5 | System Design and Architecture | 11 |
| 6 | Technology Stack | 7 |
| 7 | Token Economics | 7 |
| 8 | Fraud Detection Engine | 8 |
| 9 | Data Collection and Evaluation Methodology | 12 |
| 10 | Conclusion and Future Scope | 4 |

### Back Matter (~6 pages)
- References (25 entries, IEEE style)

---

## 📊 Key Figures

All figures are drawn in **TikZ** (vector graphics, source included):

1. **Figure 4.1** – Research gap (3×3 matrix comparing existing approaches)
2. **Figure 4.2** – System workflow sequence (8-step interaction diagram)
3. **Figure 5.1** – Four-layer architecture (User → Verification → Blockchain → Output)
4. **Figure 5.2** – Smart contract interaction diagram (11 contracts, Polygon + Fabric)
5. **Figure 5.3** – Hyperledger Fabric topology (3 orgs, endorsement policy)
6. **Figure 5.4** – Cross-layer data flow (5 numbered flows with color-coded paths)
7. **Figure 6.1** – Chainlink VRF sequence (6-step randomness generation)
8. **Figure 6.2** – ERC-4337 flow (Paymaster-sponsored gasless onboarding)
9. **Figure 7.1** – Token flow diagram (KUT issuance, sinks, treasury, DAO governance)
10. **Figure 8.1** – Fraud detection pipeline (4 stages: collect → extract → fuse → decide)
11. **Figure 9.1** – Data collection pipeline (logger → validation → split → train/test)
12. **Figure 9.2** – Evaluation design (3 split schemes: LOSO, LODO, LOAO)

---

## 📐 Format Specifications (MVSR Template)

- **Paper**: A4
- **Font**: Times New Roman, 12 pt
- **Line Spacing**: 1.5
- **Margins**: 1.5 in (left), 1 in (top/right/bottom)
- **Chapter Numbering**: Chapter-based for figures, tables, equations (e.g., Figure 5.1, Table 7.2)
- **Citations**: IEEE style, inline `\bibitem` entries in `references.tex`

### Template Rules
- Use `\chapter`, `\section`, `\subsection` for structure
- Use `amsmath` environments (`align`, `equation`) for math – **never `$$...$$`**
- Escape special characters: `\%`, `\&`, `\_`, `\#`, `\$`
- Give every figure, table, section a `\label` and refer with `\ref`
- Keep edits modular: chapter content in `chapters/*.tex`, TikZ figures in `figures/*.tex`
- **Do not edit files in `build/`** – they are generated

---

## 🔧 Troubleshooting

### Build Fails with "xdvipdfmx: Cannot open PDF"
- **Cause**: PDF is locked by a viewer (Adobe, SumatraPDF, Kiro IDE preview)
- **Fix**: Close all PDF viewers and retry

### "Package not found" errors
- **MiKTeX (Windows)**: Run `mpm --admin --update` then retry (MiKTeX auto-installs missing packages)
- **TeX Live (Linux/macOS)**: Install missing packages with `tlmgr install <package>`

### Overfull/Underfull hbox warnings
- **Non-critical**: These are layout warnings, not errors. The PDF builds successfully.
- If critical: Adjust text or add `\linebreak` / `\allowbreak` hints

---

## 📜 Citation

If you reference this report, please cite:

```bibtex
@techreport{kinesis2026capstone1,
  author = {M. Jashwanth and P. Samuel Vijay and A. Sriharsh},
  title = {Kinesis: A Fraud-Resistant, Self-Sustaining Move-to-Earn Platform},
  institution = {Mahatma Gandhi Institute of Technology},
  year = {2026},
  type = {B.Tech Capstone-I Final Report},
  address = {Hyderabad, India},
  month = {January},
  pages = {88}
}
```

---

## 🙏 Acknowledgments

This report was prepared using the **MVSR College LaTeX template** with custom TikZ diagrams and modular chapter structure.

---

**For questions or corrections, open an issue at**: [https://github.com/psamuelvijay/Kinesis/issues](https://github.com/psamuelvijay/Kinesis/issues)
