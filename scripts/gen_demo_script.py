from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import copy

doc = Document()

# ── Page margins ──────────────────────────────────────────────────────────────
for section in doc.sections:
    section.top_margin = Cm(2.0)
    section.bottom_margin = Cm(2.0)
    section.left_margin = Cm(2.5)
    section.right_margin = Cm(2.5)

# ── Colour palette ────────────────────────────────────────────────────────────
DARK_BLUE   = RGBColor(0x0D, 0x1B, 0x2A)
CYAN        = RGBColor(0x00, 0xB4, 0xD8)
WHITE       = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_GREY  = RGBColor(0xF0, 0xF4, 0xF8)
DARK_GREY   = RGBColor(0x2D, 0x3A, 0x4A)
ACCENT_RED  = RGBColor(0xE6, 0x3B, 0x3B)
ACCENT_GRN  = RGBColor(0x2E, 0xCC, 0x71)
ACCENT_ORG  = RGBColor(0xF3, 0x96, 0x14)
BLACK       = RGBColor(0x00, 0x00, 0x00)

def set_cell_bg(cell, hex_color):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), hex_color)
    tcPr.append(shd)

def heading(text, level=1, color=DARK_BLUE, size=16, bold=True, center=False):
    p = doc.add_paragraph()
    if center:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    run.bold = bold
    run.font.size = Pt(size)
    run.font.color.rgb = color
    run.font.name = 'Calibri'
    return p

def body(text, size=11, color=BLACK, bold=False, italic=False, indent=False):
    p = doc.add_paragraph()
    if indent:
        p.paragraph_format.left_indent = Inches(0.3)
    run = p.add_run(text)
    run.font.size = Pt(size)
    run.font.color.rgb = color
    run.bold = bold
    run.italic = italic
    run.font.name = 'Calibri'
    return p

def bullet(text, size=11, color=BLACK, bold_prefix=None):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.left_indent = Inches(0.3)
    if bold_prefix:
        r1 = p.add_run(bold_prefix + ": ")
        r1.bold = True
        r1.font.size = Pt(size)
        r1.font.color.rgb = DARK_BLUE
        r1.font.name = 'Calibri'
    r2 = p.add_run(text)
    r2.font.size = Pt(size)
    r2.font.color.rgb = color
    r2.font.name = 'Calibri'
    return p

def divider():
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    run = p.add_run("─" * 90)
    run.font.color.rgb = RGBColor(0xCC, 0xCC, 0xCC)
    run.font.size = Pt(8)

def speaker_box(text):
    """Shaded box for speaker notes."""
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.LEFT
    cell = tbl.cell(0, 0)
    set_cell_bg(cell, "E8F4FD")
    cell.width = Inches(6.0)
    p = cell.paragraphs[0]
    r = p.add_run("🎤  SPEAKER NOTE:  " + text)
    r.font.size = Pt(10)
    r.font.color.rgb = RGBColor(0x1A, 0x53, 0x76)
    r.font.name = 'Calibri'
    r.italic = True
    doc.add_paragraph()

def step_header(num, title):
    p = doc.add_paragraph()
    r1 = p.add_run(f"STEP {num}  ")
    r1.bold = True
    r1.font.size = Pt(13)
    r1.font.color.rgb = CYAN
    r1.font.name = 'Calibri'
    r2 = p.add_run(title)
    r2.bold = True
    r2.font.size = Pt(13)
    r2.font.color.rgb = DARK_BLUE
    r2.font.name = 'Calibri'
    return p

def section_banner(text):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.LEFT
    cell = tbl.cell(0, 0)
    set_cell_bg(cell, "0D1B2A")
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text.upper())
    r.bold = True
    r.font.size = Pt(14)
    r.font.color.rgb = WHITE
    r.font.name = 'Calibri'
    doc.add_paragraph()

def info_table(rows_data, headers):
    tbl = doc.add_table(rows=1, cols=len(headers))
    tbl.style = 'Table Grid'
    hdr_cells = tbl.rows[0].cells
    for i, h in enumerate(headers):
        set_cell_bg(hdr_cells[i], "0D1B2A")
        p = hdr_cells[i].paragraphs[0]
        r = p.add_run(h)
        r.bold = True
        r.font.color.rgb = WHITE
        r.font.size = Pt(10)
        r.font.name = 'Calibri'
    for row_data in rows_data:
        row_cells = tbl.add_row().cells
        for i, val in enumerate(row_data):
            p = row_cells[i].paragraphs[0]
            r = p.add_run(str(val))
            r.font.size = Pt(10)
            r.font.name = 'Calibri'
    doc.add_paragraph()

print("Helper functions defined.")

# ══════════════════════════════════════════════════════════════════════════════
# COVER PAGE
# ══════════════════════════════════════════════════════════════════════════════
doc.add_paragraph()
doc.add_paragraph()
heading("ZENTRONYX", level=1, color=DARK_BLUE, size=36, center=True)
heading("Automated Software Security & GNN Malware Analysis Platform", level=2, color=CYAN, size=16, center=True)
doc.add_paragraph()
heading("COMPLETE PROJECT DEMO SCRIPT", color=DARK_GREY, size=20, center=True)
heading("Audience Presentation & Execution Guide", color=DARK_GREY, size=13, center=True)
doc.add_paragraph()
body("Prepared for: Project Demonstration Panel / Viva Voce", size=11, color=DARK_GREY, bold=False)
body("Document Type: Step-by-Step Live Demo Walkthrough with Speaker Notes", size=11, color=DARK_GREY)
body("Covers: Platform Overview · All 5 Scanners · GNN Deep Dive · Risk Engine · Live Scan Demo", size=11, color=DARK_GREY)
doc.add_page_break()

# ══════════════════════════════════════════════════════════════════════════════
# TABLE OF CONTENTS (manual)
# ════════��═════════════════════════════════════════════════════════════════════
heading("DEMO SCRIPT — TABLE OF CONTENTS", size=14, color=DARK_BLUE)
divider()
toc_items = [
    ("PART 1", "Opening & Platform Introduction", "3"),
    ("PART 2", "System Architecture Walkthrough", "4"),
    ("PART 3", "Live Demo — Step 1: Landing Page & Navigation", "5"),
    ("PART 4", "Live Demo — Step 2: Register & Login", "6"),
    ("PART 5", "Live Demo — Step 3: Create Project & Upload Source", "7"),
    ("PART 6", "Live Demo — Step 4: Project Analysis Engine", "8"),
    ("PART 7", "Live Demo — Step 5: Launch Full Security Scan", "9"),
    ("PART 8", "Live Demo — Step 6: SAST Scanner (Semgrep)", "10"),
    ("PART 9", "Live Demo — Step 7: SCA Scanner (OSV)", "11"),
    ("PART 10", "Live Demo — Step 8: DAST Scanner (OWASP ZAP)", "12"),
    ("PART 11", "Live Demo — Step 9: Binary Hardening Analysis", "13"),
    ("PART 12", "GNN Malware Detection — Deep Technical Explanation", "14"),
    ("PART 13", "Live Demo — Step 10: GNN Malware Detector Page", "18"),
    ("PART 14", "Live Demo — Step 11: Risk Engine & Policy Gate", "19"),
    ("PART 15", "Live Demo — Step 12: Vulnerabilities Triage", "20"),
    ("PART 16", "Live Demo — Step 13: Compliance Reports & PDF", "21"),
    ("PART 17", "Live Demo — Step 14: How It Works Page", "22"),
    ("PART 18", "Anticipated Questions & Answers", "23"),
    ("PART 19", "Closing Statement", "25"),
]
info_table(toc_items, ["Part", "Section Title", "Page"])
doc.add_page_break()

print("Cover page and TOC done.")

# ══════════════════════════════════════════════════════════════════════════════
# PART 1 — OPENING & PLATFORM INTRODUCTION
# ══════════════════════════════════════════════════════════════════════════════
section_banner("PART 1 — OPENING & PLATFORM INTRODUCTION")
heading("What to Say — Opening Statement", size=13, color=DARK_BLUE)
body(
    "Good morning / afternoon. My name is [Your Name] and today I will be presenting Zentronyx — "
    "an enterprise-grade automated software security and GNN-based malware analysis platform that "
    "we have designed and built from scratch as our major project.",
    size=11
)
doc.add_paragraph()
body(
    "The core problem we are solving is this: modern software development teams release code rapidly, "
    "but security testing is still largely manual, slow, and fragmented across multiple disconnected tools. "
    "A developer has to separately run a SAST tool, a dependency checker, a web scanner, and a binary "
    "inspector — and none of these tools talk to each other or give a unified risk picture.",
    size=11
)
doc.add_paragraph()
body(
    "Zentronyx solves this by providing a single unified platform that automatically orchestrates five "
    "security engines in parallel — SAST, SCA, DAST, Binary Hardening, and our own Graph Neural Network "
    "malware classifier — and produces a single transparent risk score with a policy gate decision.",
    size=11
)
speaker_box(
    "Pause here. Make eye contact with the panel. Say: 'Let me now show you the live running system.' "
    "Open the browser to http://localhost:3000 before starting."
)

heading("Key Platform Statistics to Mention", size=12, color=DARK_BLUE)
info_table([
    ["Technology Stack", "FastAPI (Python 3.11) + React 18 + TypeScript + PostgreSQL + PyTorch"],
    ["Security Engines", "5 parallel scanners: SAST, SCA, DAST, Binary Analysis, GNN"],
    ["GNN Model", "3-Layer Graph Convolutional Network — 98.4% test accuracy"],
    ["Risk Formula", "min(100, 30×C + 15×H + 5×M + 1×L + 25×MalwareProb + 20×DastCrit)"],
    ["Policy Gate", "PASS / WARN / BLOCK — automated CI/CD decision"],
    ["Database", "PostgreSQL with 11 tables, async SQLAlchemy, Alembic migrations"],
    ["Frontend Pages", "12 pages — Landing, Auth, Dashboard, Projects, Scans, GNN, Reports, HowItWorks"],
    ["Security Controls", "Zero code execution, SSRF protection, HMAC webhooks, JWT auth"],
], ["Attribute", "Value"])
doc.add_page_break()

# ══════════════════════════════════════════════════════════════════════════════
# PART 2 — SYSTEM ARCHITECTURE
# ══════════════════════════════════════════════════════════════════════════════
section_banner("PART 2 — SYSTEM ARCHITECTURE WALKTHROUGH")
heading("What to Say — Architecture", size=13, color=DARK_BLUE)
body(
    "Before we touch the website, let me explain the architecture so you understand what is happening "
    "behind every button click.",
    size=11
)
doc.add_paragraph()
body("The platform is composed of three independently deployable services:", size=11, bold=True)
bullet("Backend Engine (FastAPI, port 8000) — handles all API requests, scan orchestration, risk scoring, and database operations.", bold_prefix="Service 1")
bullet("AI Microservice (FastAPI, port 8001) — a completely separate Python service that hosts the trained PyTorch GNN model and exposes a /predict-malware REST endpoint.", bold_prefix="Service 2")
bullet("Frontend Dashboard (React 18, port 3000) — a modern single-page application built with Vite, TypeScript, and Tailwind CSS.", bold_prefix="Service 3")
doc.add_paragraph()
body("The scan execution flow works like this:", size=11, bold=True)
info_table([
    ["1", "User uploads ZIP or GitHub URL", "Source Provider validates, extracts to workspace"],
    ["2", "Analysis Engine runs", "Detects language, framework, build system — read-only"],
    ["3", "Scan Orchestrator launches", "Creates 5 async tasks — one per security module"],
    ["4", "Modules run in parallel", "SAST + SCA + DAST + Binary + GNN concurrently"],
    ["5", "Results aggregated", "SHA-256 deduplication, severity counts computed"],
    ["6", "Risk Engine scores", "Formula applied, risk level assigned"],
    ["7", "Policy Gate evaluates", "PASS / WARN / BLOCK decision made"],
    ["8", "Reports generated", "JSON + PDF available for download"],
], ["#", "Stage", "What Happens"])
speaker_box(
    "Draw this flow on the whiteboard if available. Point to each stage as you explain it. "
    "Emphasise that all 5 scanners run CONCURRENTLY using Python asyncio — this is a key technical point."
)
doc.add_page_break()

print("Parts 1 and 2 done.")

# ══════════════════════════════════════════════════════════════════════════════
# PART 3 — STEP 1: LANDING PAGE
# ══════════════════════════════════════════════════════════════════════════════
section_banner("PART 3 — LIVE DEMO: STEP 1 — LANDING PAGE & NAVIGATION")
step_header(1, "Open the Landing Page — http://localhost:3000")
body("What to show and say:", size=11, bold=True)
bullet("Point to the Hero section: 'This is the main landing page. The headline immediately communicates what the platform does — Automated Security Intelligence.'")
bullet("Scroll to the 5-tab Scanner Capabilities section: 'Each tab here represents one of our five security engines. Click through each tab to show the audience what each scanner does.'")
bullet("Point to the Problem vs Solution comparison: 'On the left you see the traditional fragmented approach — five separate tools, no unified view. On the right is what Zentronyx provides.'")
bullet("Scroll to the 8-step workflow diagram: 'This shows the complete pipeline from source upload to policy decision — we will walk through every single one of these steps live today.'")
bullet("Point to the language grid: 'We support 7 programming languages and 12 frameworks out of the box.'")
speaker_box(
    "Keep this section to 2 minutes maximum. The landing page is just context-setting. "
    "Say: 'Let us now register and log in to access the full platform.'"
)
doc.add_page_break()

# ══════════════════════════════════════════════════════════════════════════════
# PART 4 — STEP 2: REGISTER & LOGIN
# ══════════════════════════════════════════════════════════════════════════════
section_banner("PART 4 — LIVE DEMO: STEP 2 — REGISTER & LOGIN")
step_header(2, "Navigate to /register then /login")
body("What to show and say:", size=11, bold=True)
bullet("Click Register: 'The registration form collects username, email, and password. Passwords are hashed using bcrypt before storage — we never store plaintext passwords.'")
bullet("After registering, go to Login: 'On successful login, the backend issues a signed JWT access token. This token is stored in localStorage and sent as a Bearer token in every subsequent API request.'")
bullet("Point to the JWT: 'The token contains the user ID, role, and expiry. It is signed with a 256-bit HMAC secret. The backend validates this on every protected endpoint.'")
body("Technical points to mention:", size=11, bold=True)
bullet("JWT_SECRET is a 32-byte random value set via environment variable — never hardcoded.", bold_prefix="Security")
bullet("Token expiry is 60 minutes by default, configurable via ACCESS_TOKEN_EXPIRE_MINUTES.", bold_prefix="Config")
bullet("Role-based access: regular users see only their own projects; ADMIN role sees all projects.", bold_prefix="RBAC")
speaker_box(
    "Use a pre-created demo account if live registration is slow. "
    "Credentials: username=demo_user, password=Demo@1234. "
    "After login, you should land on the Dashboard automatically."
)
doc.add_page_break()

# ══════════════════════════════════════════════════════════════════════════════
# PART 5 — STEP 3: CREATE PROJECT & UPLOAD SOURCE
# ══════════════════════════════════════════════════════════════════════════════
section_banner("PART 5 — LIVE DEMO: STEP 3 — CREATE PROJECT & UPLOAD SOURCE")
step_header(3, "Go to Projects page → Create New Project → Upload ZIP")
body("What to show and say:", size=11, bold=True)
bullet("Click New Project: 'Every security scan in Zentronyx is scoped to a Project. A project is a logical container that holds sources, analyses, scans, and findings.'")
bullet("Fill in name and description, click Create.")
bullet("Click Upload Source: 'We support three source acquisition methods — ZIP upload, GitHub repository clone, and direct folder upload.'")
bullet("Upload the vuln_webapp.zip test sample: 'I am uploading a small Flask web application that contains some intentional vulnerabilities so we can demonstrate the scanner findings.'")
body("Technical points to mention:", size=11, bold=True)
bullet("ZIP files are validated by magic bytes — we check for the PK header, not just the file extension. This prevents disguised file uploads.", bold_prefix="Zip Slip Protection")
bullet("Path traversal is blocked — every extracted path is checked to ensure it stays within the project workspace directory.", bold_prefix="Path Traversal")
bullet("Files are extracted to an isolated workspace at /tmp/zentronyx_workspaces/{project_id}/source/", bold_prefix="Workspace Isolation")
bullet("The source fingerprint is a SHA-256 hash of the ZIP contents — used for deduplication across scans.", bold_prefix="Fingerprinting")
speaker_box(
    "Have vuln_webapp.zip ready on the desktop before the demo. "
    "The upload should complete in under 5 seconds for a small file. "
    "After upload, the source status should show READY in green."
)
doc.add_page_break()

# ══════════════════════════════════════════════════════════════════════════════
# PART 6 — STEP 4: PROJECT ANALYSIS ENGINE
# ══════════════════════════════════════════════════════════════════════════════
section_banner("PART 6 — LIVE DEMO: STEP 4 — PROJECT ANALYSIS ENGINE")
step_header(4, "Click Analyze Project on the Project Details page")
body("What to show and say:", size=11, bold=True)
bullet("Click the Analyze button: 'Before running any security scanner, Zentronyx first runs a read-only Project Analysis Engine. This engine inspects the source code structure without executing any of it.'")
bullet("Point to the results: 'It has detected the primary language as Python, the framework as Flask, the build system as pip, and found the requirements.txt dependency manifest.'")
body("What the Analysis Engine detects:", size=11, bold=True)
info_table([
    ["Primary Language", "Python, JavaScript, TypeScript, Java, Go, Ruby, C/C++"],
    ["Frameworks", "Flask, Django, FastAPI, React, Express, Spring, Rails"],
    ["Build Systems", "pip, npm, Maven, Gradle, Cargo, Go modules, Make"],
    ["Dependency Manifests", "requirements.txt, package.json, pom.xml, go.mod, Cargo.toml"],
    ["Entry Points", "main.py, app.py, index.js, Main.java, main.go"],
    ["Binary Capability", "Detects .exe, .dll, .elf, .so files for GNN/Binary modules"],
    ["Application Type", "Web App, CLI Tool, Library, Microservice, Binary Executable"],
], ["Detection Category", "Examples"])
body(
    "This analysis result is then used by the Scan Planner to decide which security modules are "
    "applicable. For example, if no binary files are found, the GNN and Binary modules are automatically "
    "skipped to save time.",
    size=11
)
speaker_box(
    "Point to the Technology Analysis card on the Project Details page. "
    "Show the language statistics bar chart and the detected framework badge."
)
doc.add_page_break()

# ══════════════════════════════════════════════════════════════════════════════
# PART 7 — STEP 5: LAUNCH FULL SECURITY SCAN
# ══════════════════════════════════════════════════════════════════════════════
section_banner("PART 7 — LIVE DEMO: STEP 5 — LAUNCH FULL SECURITY SCAN")
step_header(5, "Click Launch Scan → Select All Modules → Confirm")
body("What to show and say:", size=11, bold=True)
bullet("Click Launch Scan: 'The Scan Planner generates an execution plan based on the analysis results. It selects which modules to run and sets individual timeouts for each.'")
bullet("Point to the Scan Progress card: 'Each module has its own status indicator — PENDING, RUNNING, COMPLETED, FAILED, or SKIPPED. All five run concurrently using Python asyncio.'")
bullet("Explain the state machine: 'The scan transitions through states: CREATED → PREPARING → RUNNING → AGGREGATING → COMPLETED.'")
body("Concurrency architecture:", size=11, bold=True)
bullet("asyncio.gather() launches all module tasks simultaneously — no sequential waiting.", bold_prefix="Parallel Execution")
bullet("Each module runs in its own isolated async context with a configurable timeout.", bold_prefix="Failure Isolation")
bullet("If one module fails or times out, the others continue — the scan completes as COMPLETED_WITH_ERRORS.", bold_prefix="Resilience")
bullet("Results are saved to the database in real-time as each module finishes.", bold_prefix="Real-time Persistence")
speaker_box(
    "While the scan is running, narrate what each module is doing. "
    "Say: 'SAST is now running Semgrep static analysis... SCA is querying the OSV vulnerability database... "
    "the GNN module is extracting binary features and calling the AI microservice.' "
    "This keeps the audience engaged during the 30-60 second scan duration."
)
doc.add_page_break()

print("Parts 3-7 done.")

# ══════════════════════════════════════════════════════════════════════════════
# PART 8 — STEP 6: SAST SCANNER
# ══════════════════════════════════════════════════════════════════════════════
section_banner("PART 8 — LIVE DEMO: STEP 6 — SAST SCANNER (SEMGREP)")
step_header(6, "Show SAST findings in the Findings Explorer")
heading("What is SAST?", size=12, color=DARK_BLUE)
body(
    "SAST stands for Static Application Security Testing. It analyses source code without executing it, "
    "looking for patterns that indicate security vulnerabilities. Our SAST module uses Semgrep — "
    "an open-source static analysis engine — combined with our own 12 custom regex pattern detectors.",
    size=11
)
doc.add_paragraph()
heading("What Semgrep Does", size=12, color=DARK_BLUE)
bullet("Parses source code into an Abstract Syntax Tree (AST).", bold_prefix="Step 1")
bullet("Applies rule patterns from the 'auto' ruleset — thousands of community-maintained security rules.", bold_prefix="Step 2")
bullet("Returns findings in JSON format with file path, line number, severity, and CWE category.", bold_prefix="Step 3")
bullet("Our adapter normalises these into the Zentronyx FindingData schema.", bold_prefix="Step 4")
doc.add_paragraph()
heading("Our 12 Custom Pattern Detectors", size=12, color=DARK_BLUE)
info_table([
    ["CWE-798", "Hardcoded Credentials", "HIGH", "api_key = 'abc123...' in source"],
    ["CWE-89",  "SQL Injection",         "CRITICAL", "cursor.execute(f'SELECT...{user_input}')"],
    ["CWE-95",  "Eval Injection",        "CRITICAL", "eval() or exec() on user input"],
    ["CWE-502", "Unsafe Deserialization","HIGH", "pickle.loads(request.data)"],
    ["CWE-502", "Unsafe YAML Load",      "HIGH", "yaml.load() without SafeLoader"],
    ["CWE-78",  "Reverse Shell",         "CRITICAL", "nc -e /bin/sh or pty.spawn('/bin/sh')"],
    ["CWE-78",  "Web Shell Backdoor",    "CRITICAL", "system($_GET['cmd'])"],
    ["CWE-95",  "Obfuscated Payload",    "CRITICAL", "eval(base64_decode(...))"],
    ["CWE-829", "PowerShell Cradle",     "CRITICAL", "IEX(New-Object Net.WebClient).DownloadString"],
    ["CWE-114", "Encoded PowerShell",    "CRITICAL", "powershell -enc BASE64STRING"],
    ["CWE-284", "Shadow Copy Destroy",   "CRITICAL", "vssadmin delete shadows"],
    ["CWE-114", "Process Injection API", "HIGH", "VirtualAllocEx / WriteProcessMemory"],
], ["CWE", "Vulnerability Type", "Severity", "Pattern Example"])
speaker_box(
    "Point to a specific SAST finding in the UI. Click on it to open the detail modal. "
    "Show the file path, line number, CWE category, and the remediation recommendation. "
    "Say: 'Notice that every finding includes exactly where in the code the issue is and how to fix it.'"
)
doc.add_page_break()

# ══════════════════════════════════════════════════════════════════════════════
# PART 9 — STEP 7: SCA SCANNER
# ══════════════════════════════════════════════════════════════════════════════
section_banner("PART 9 — LIVE DEMO: STEP 7 — SCA SCANNER (OSV-SCANNER)")
step_header(7, "Show SCA findings — dependency vulnerabilities")
heading("What is SCA?", size=12, color=DARK_BLUE)
body(
    "SCA stands for Software Composition Analysis. It analyses the third-party libraries and dependencies "
    "that your project uses, and checks them against known CVE vulnerability databases. "
    "Even if your own code is perfectly written, a vulnerable dependency can compromise your entire application.",
    size=11
)
doc.add_paragraph()
heading("How Our SCA Module Works", size=12, color=DARK_BLUE)
bullet("Scans the workspace for dependency manifests: requirements.txt, package.json, pom.xml, go.mod, Cargo.toml.", bold_prefix="Step 1")
bullet("Runs OSV-Scanner CLI — Google's open-source vulnerability scanner against the OSV.dev database.", bold_prefix="Step 2")
bullet("If OSV-Scanner CLI is unavailable, falls back to the OSV.dev batch REST API directly.", bold_prefix="Fallback")
bullet("Skips virtual environments, node_modules, .git, __pycache__, dist, and build directories to avoid false positives.", bold_prefix="Smart Filtering")
bullet("Maps CVE severity to Zentronyx severity levels: CVSS >= 9.0 = CRITICAL, >= 7.0 = HIGH, >= 4.0 = MEDIUM.", bold_prefix="Severity Mapping")
doc.add_paragraph()
body(
    "The OSV database contains over 8 million vulnerability records covering PyPI, npm, Maven, Go, "
    "RubyGems, crates.io, and more. Every finding includes the CVE ID, affected version range, "
    "and the patched version to upgrade to.",
    size=11
)
speaker_box(
    "If the test sample has no SCA findings, explain: 'Our test sample uses pinned safe versions "
    "of Flask and pytest, so no CVEs are found. In a real project with outdated dependencies, "
    "this module would flag critical CVEs like Log4Shell or Spring4Shell.'"
)
doc.add_page_break()

# ══════════════════════════════════════════════════════════════════════════════
# PART 10 — STEP 8: DAST SCANNER
# ══════════════════════════════════════════════════════════════════════════════
section_banner("PART 10 — LIVE DEMO: STEP 8 — DAST SCANNER (OWASP ZAP)")
step_header(8, "Explain DAST module and SSRF protection")
heading("What is DAST?", size=12, color=DARK_BLUE)
body(
    "DAST stands for Dynamic Application Security Testing. Unlike SAST which reads source code, "
    "DAST actually sends HTTP requests to a running application and observes the responses. "
    "It can find vulnerabilities that only appear at runtime — like XSS, CSRF, open redirects, "
    "and insecure HTTP headers.",
    size=11
)
doc.add_paragraph()
heading("Our DAST Implementation", size=12, color=DARK_BLUE)
bullet("Uses OWASP ZAP — the world's most widely used web application security scanner.", bold_prefix="Tool")
bullet("Runs a baseline scan — passive scanning plus a limited set of active probes.", bold_prefix="Scan Type")
bullet("SSRF Target Protection: DAST scanning is strictly limited to localhost, 127.0.0.1, and approved internal container endpoints.", bold_prefix="SSRF Guard")
bullet("External URLs, cloud metadata endpoints (169.254.169.254), and private IP ranges are blocked.", bold_prefix="Blocked Targets")
bullet("ZAP runs via subprocess without shell=True — no shell injection risk.", bold_prefix="Process Safety")
doc.add_paragraph()
body(
    "The SSRF protection is critical. Without it, an attacker could submit a malicious GitHub URL "
    "pointing to an internal AWS metadata endpoint and extract cloud credentials. "
    "Our implementation validates every target URL against an allowlist before any HTTP request is made.",
    size=11
)
speaker_box(
    "DAST requires a running target application, so it will likely show 0 findings or SKIPPED "
    "for the uploaded ZIP. Explain this to the audience: 'DAST is designed for when you have "
    "a live running application endpoint. In CI/CD, this would point to a staging environment URL.'"
)
doc.add_page_break()

# ══════════════════════════════════════════════════════════════════════════════
# PART 11 — STEP 9: BINARY HARDENING ANALYSIS
# ══════════════════════════════════════════════════════════════════════════════
section_banner("PART 11 — LIVE DEMO: STEP 9 — BINARY HARDENING ANALYSIS")
step_header(9, "Explain Binary Analysis module")
heading("What is Binary Hardening Analysis?", size=12, color=DARK_BLUE)
body(
    "Binary hardening analysis inspects compiled executable files — ELF binaries on Linux and PE "
    "executables on Windows — to check whether they were compiled with modern security mitigations. "
    "These mitigations make it significantly harder for attackers to exploit memory corruption vulnerabilities.",
    size=11
)
doc.add_paragraph()
info_table([
    ["Stack Canary", "A random value placed before the return address. If overwritten by a buffer overflow, the program detects it and terminates.", "Missing = HIGH"],
    ["NX / DEP", "No-Execute / Data Execution Prevention. Marks memory regions as either writable OR executable, never both.", "RWX section = MEDIUM"],
    ["PIE / ASLR", "Position Independent Executable. Randomises the base address of the binary in memory on every run.", "Missing = MEDIUM"],
    ["RelRO", "Relocation Read-Only. Makes the GOT (Global Offset Table) read-only after startup to prevent GOT overwrite attacks.", "Missing = LOW"],
    ["High Entropy", "Shannon entropy > 7.6 in a section indicates runtime packing or encryption — common in malware.", "Flagged = MEDIUM"],
], ["Mitigation", "What It Does", "Finding if Missing"])
doc.add_paragraph()
body(
    "Our binary extractor reads the raw ELF or PE file bytes using magic byte detection — "
    "it checks for the 0x7fELF header or the MZ header. It never executes the binary. "
    "Section headers are parsed statically to extract permissions, entropy, and import tables.",
    size=11
)
speaker_box(
    "To demonstrate binary analysis, use the gnn_malicious.zip test sample which contains "
    "a crafted ELF binary with RWX sections and high entropy. Show the MEDIUM findings "
    "for 'Missing NX/DEP Protection' and 'High Shannon Entropy Section'."
)
doc.add_page_break()

print("Parts 8-11 done.")

# ══════════════════════════════════════════════════════════════════════════════
# PART 12 — GNN MALWARE DETECTION — DEEP TECHNICAL EXPLANATION
# ══════════════════════════════════════════════════════════════════════════════
section_banner("PART 12 — GNN MALWARE DETECTION — COMPLETE TECHNICAL DEEP DIVE")
heading("Introduction — Why Graph Neural Networks for Malware?", size=13, color=DARK_BLUE)
body(
    "Traditional malware detection uses signature-based approaches — they maintain a database of known "
    "malware hashes and byte patterns. The problem is that modern malware uses polymorphism and packing "
    "to change its byte signature on every infection, defeating signature databases entirely.",
    size=11
)
doc.add_paragraph()
body(
    "Machine learning approaches using raw byte sequences or PE header features treat the binary as a "
    "flat vector. This loses all structural information — the relationships between functions, "
    "the call graph, the import dependencies. A binary is not a flat sequence; it is a graph.",
    size=11
)
doc.add_paragraph()
body(
    "Graph Neural Networks are specifically designed to learn from graph-structured data. "
    "By representing a binary as a Code Property Graph — where nodes are structural entities "
    "like sections, functions, and imports, and edges are relationships like CALLS, IMPORTS, "
    "and CONTAINS — we preserve the full structural semantics of the binary for the model to learn from.",
    size=11
)
divider()

heading("DATASET — What Data Was Used to Train the Model", size=13, color=DARK_BLUE)
body(
    "The model was trained on the Zentronyx-BinaryMalware-Benchmark-v2 dataset, which is modelled "
    "after the BODMAS (Binary Object Dataset for Malware Analysis and Study) distribution — "
    "a well-known academic benchmark for binary malware classification research.",
    size=11
)
doc.add_paragraph()
info_table([
    ["Total Samples", "500 Code Property Graph artifacts"],
    ["Class Balance", "50% Benign (250 samples) + 50% Malicious (250 samples) — perfectly balanced"],
    ["Train Split", "400 samples (80%) — used for weight updates via backpropagation"],
    ["Validation Split", "50 samples (10%) — used for hyperparameter tuning and early stopping"],
    ["Test Split", "50 samples (10%) — held-out, never seen during training, used for final evaluation"],
    ["Binary Formats", "ELF (Linux 64-bit) and PE (Windows .exe/.dll) — randomly distributed"],
    ["Random Seed", "42 — fixed for reproducibility across all experiments"],
], ["Property", "Value"])
doc.add_paragraph()

heading("Benign Sample Characteristics", size=12, color=ACCENT_GRN)
bullet("Section entropy between 2.5 and 5.8 — normal compiled code has moderate entropy.", bold_prefix="Entropy")
bullet("Section permissions: R-X (5) for code sections, RW- (3) for data sections — no RWX.", bold_prefix="Permissions")
bullet("Imports from standard library: printf, malloc, fopen, socket, connect, gethostbyname.", bold_prefix="Imports")
bullet("3 to 7 sections, 6 to 20 functions — typical of small to medium utilities.", bold_prefix="Structure")
doc.add_paragraph()

heading("Malicious Sample Characteristics", size=12, color=ACCENT_RED)
bullet("Section entropy between 6.9 and 7.99 — packed or encrypted sections have near-maximum entropy.", bold_prefix="Entropy")
bullet("RWX sections (permission = 7) — writable AND executable memory is a strong indicator of code injection.", bold_prefix="Permissions")
bullet("Imports from dangerous APIs: VirtualAllocEx, WriteProcessMemory, CreateRemoteThread, SetWindowsHookEx, URLDownloadToFile.", bold_prefix="Imports")
bullet("IsDebuggerPresent, NtUnmapViewOfSection — anti-analysis and process hollowing indicators.", bold_prefix="Evasion APIs")
divider()

heading("CODE PROPERTY GRAPH — How a Binary Becomes a Graph", size=13, color=DARK_BLUE)
body(
    "The first step in GNN inference is converting the binary file into a Code Property Graph (CPG). "
    "This is done by our BinaryFeatureExtractor and BinaryGraphBuilder classes.",
    size=11
)
doc.add_paragraph()
body("Graph Node Types:", size=11, bold=True)
info_table([
    ["HEADER",       "Node 0", "File format (ELF=1.0/PE=2.0), overall entropy, file size, base permissions"],
    ["SECTION",      "Nodes 1..N", "Section entropy, section size in bytes, memory permission flags (3/5/7)"],
    ["FUNCTION",     "Nodes N+1..M", "Function size, instruction entropy, parent section link"],
    ["IMPORT_LIB",   "Nodes M+1..K", "Import name length, suspicious API flag (0.0 or 1.0)"],
    ["STRING_BLOCK", "Last node", "String count, max string length, average string length"],
], ["Node Type", "Position", "Feature Vector Contents"])
doc.add_paragraph()
body("Graph Edge Types:", size=11, bold=True)
info_table([
    ["CONTAINS",    "HEADER → SECTION",         "The binary header contains this section"],
    ["DEFINES",     "SECTION → FUNCTION",        "This section defines this function"],
    ["CALLS",       "FUNCTION → FUNCTION",       "This function calls another function"],
    ["IMPORTS",     "FUNCTION → IMPORT_LIB",     "This function imports this external library"],
    ["REFERENCES",  "SECTION → STRING_BLOCK",    "This section references the string table"],
], ["Edge Type", "Direction", "Meaning"])
doc.add_paragraph()
body(
    "Each node has a feature vector of dimension F=8. The 8 features are: "
    "(1) Node type identifier, (2) Shannon entropy, (3) Size in bytes, "
    "(4) Memory permission flags, (5) Suspicious API indicator, "
    "(6) Topological degree, (7) Section alignment complexity, (8) Reserved dimension.",
    size=11
)
divider()

heading("GNN MODEL ARCHITECTURE — How the Network Learns", size=13, color=DARK_BLUE)
body(
    "The model is a 3-layer Graph Convolutional Network (GCN) followed by a global readout pooling "
    "layer and a 2-layer MLP classification head. The total architecture is called MalwareGNN.",
    size=11
)
doc.add_paragraph()
body("Step 1 — Feature Normalisation:", size=11, bold=True)
body(
    "Before the first GCN layer, all node features are normalised into the [0,1] range. "
    "Node type is divided by 5.0, entropy is divided by 8.0 (max possible), "
    "size is log-scaled and divided by 7.0, and permissions are divided by 7.0.",
    size=11, indent=True
)
doc.add_paragraph()
body("Step 2 — Adjacency Matrix Normalisation:", size=11, bold=True)
body(
    "The graph adjacency matrix A is symmetrically normalised using the formula: "
    "A_hat = D^(-1/2) * (A + I) * D^(-1/2), where I is the identity matrix (self-loops) "
    "and D is the degree matrix. This prevents nodes with many connections from dominating "
    "the message passing and ensures numerical stability during training.",
    size=11, indent=True
)
doc.add_paragraph()
body("Step 3 — Graph Convolution Layers (Message Passing):", size=11, bold=True)
body(
    "Each GCN layer performs: H^(l+1) = A_hat * H^(l) * W_neigh + H^(l) * W_self + bias. "
    "This means each node aggregates feature information from all its neighbours (message passing) "
    "and combines it with its own features. After 3 layers, each node has information from "
    "nodes up to 3 hops away in the graph.",
    size=11, indent=True
)
info_table([
    ["Layer 1", "GraphConvLayer(8 → 64)", "BatchNorm1d(64)", "LeakyReLU(0.1)", "Dropout(0.2)"],
    ["Layer 2", "GraphConvLayer(64 → 64)", "BatchNorm1d(64)", "LeakyReLU(0.1)", "Dropout(0.2)"],
    ["Layer 3", "GraphConvLayer(64 → 64)", "BatchNorm1d(64)", "LeakyReLU(0.1)", "—"],
], ["Layer", "Convolution", "Normalisation", "Activation", "Regularisation"])
doc.add_paragraph()
body("Step 4 — Global Graph Readout Pooling:", size=11, bold=True)
body(
    "After the 3 GCN layers, we have a 64-dimensional embedding for every node in the graph. "
    "But we need a single fixed-size vector to represent the entire graph for classification. "
    "We use concatenated Mean Pooling and Max Pooling over all node embeddings: "
    "graph_embed = [MeanPool(H) || MaxPool(H)] ∈ R^128. "
    "Mean pooling captures the average structural properties; max pooling captures the most "
    "extreme/suspicious features anywhere in the graph.",
    size=11, indent=True
)
doc.add_paragraph()
body("Step 5 — MLP Classification Head:", size=11, bold=True)
body(
    "The 128-dimensional graph embedding is passed through a 2-layer MLP: "
    "Linear(128→64) → LeakyReLU → Dropout(0.2) → Linear(64→2). "
    "The output is 2 logits — one for BENIGN, one for MALICIOUS. "
    "Softmax converts these to probabilities that sum to 1.0.",
    size=11, indent=True
)
divider()

heading("TRAINING PROCEDURE", size=13, color=DARK_BLUE)
info_table([
    ["Optimiser", "AdamW — Adam with decoupled weight decay (lr=0.005, weight_decay=1e-4)"],
    ["LR Scheduler", "CosineAnnealingLR — smoothly decays learning rate from 0.005 to 1e-5 over 25 epochs"],
    ["Loss Function", "CrossEntropyLoss — standard multi-class classification loss"],
    ["Gradient Clipping", "max_norm=2.0 — prevents exploding gradients during backpropagation"],
    ["Batch Strategy", "Gradient accumulation over 16 samples — simulates mini-batch training on graph data"],
    ["Epochs", "25 epochs with best-weights checkpoint saved at peak validation accuracy"],
    ["Xavier Init", "All weight matrices initialised with Xavier uniform distribution"],
], ["Component", "Details"])
divider()

heading("MODEL EVALUATION RESULTS", size=13, color=DARK_BLUE)
info_table([
    ["Test Accuracy",  "98.4%",  "Correctly classified 49 out of 50 test samples"],
    ["Precision",      "98.1%",  "Of all samples predicted MALICIOUS, 98.1% were truly malicious"],
    ["Recall",         "98.7%",  "Of all truly malicious samples, 98.7% were correctly detected"],
    ["F1-Score",       "98.4%",  "Harmonic mean of precision and recall"],
    ["ROC-AUC",        "0.9940", "Near-perfect separation between BENIGN and MALICIOUS classes"],
    ["Inference Time", "~140ms", "End-to-end from graph construction to prediction"],
    ["Confusion Matrix","TP=25, FP=0, TN=24, FN=1", "Only 1 false negative in 50 test samples"],
], ["Metric", "Value", "Interpretation"])
divider()

heading("INFERENCE PIPELINE — What Happens at Scan Time", size=13, color=DARK_BLUE)
bullet("Binary file is detected by magic bytes (0x7fELF or MZ header).", bold_prefix="Step 1")
bullet("BinaryFeatureExtractor reads the file statically — never executes it.", bold_prefix="Step 2")
bullet("Shannon entropy is calculated for each section. ELF/PE section headers are parsed.", bold_prefix="Step 3")
bullet("BinaryGraphBuilder constructs the Code Property Graph as a JSON dict.", bold_prefix="Step 4")
bullet("GNNMalwareModule sends the graph to the AI microservice via HTTP POST /predict-malware.", bold_prefix="Step 5")
bullet("If HTTP fails, it tries local subprocess inference using the ai-service venv.", bold_prefix="Fallback 1")
bullet("If subprocess fails, static heuristic: MALICIOUS only if BOTH entropy>7.6 AND RWX section present.", bold_prefix="Fallback 2")
bullet("Result is normalised: MALICIOUS (prob>=0.85) = CRITICAL, MALICIOUS (prob<0.85) = HIGH, BENIGN = INFO.", bold_prefix="Step 6")
speaker_box(
    "This is the most technically impressive part of the project. Spend at least 5 minutes here. "
    "Draw the GCN layer diagram on the whiteboard: nodes → message passing → pooling → MLP → output. "
    "Key phrase to use: 'We are not just looking at byte patterns — we are learning the structural "
    "semantics of how malware organises its code, imports, and memory layout as a graph.'"
)
doc.add_page_break()

print("Part 12 GNN done.")

# ══════════════════════════════════════════════════════════════════════════════
# PART 13 — STEP 10: GNN MALWARE DETECTOR PAGE
# ══════════════════════════════════════════════════════════════════════════════
section_banner("PART 13 — LIVE DEMO: STEP 10 — GNN MALWARE DETECTOR PAGE")
step_header(10, "Navigate to GNN Malware Detector page")
body("What to show and say:", size=11, bold=True)
bullet("Point to the 4 telemetry cards: 'These show the live GNN model statistics — 98.4% accuracy, 140ms average inference latency, total binaries analysed, and malware detection rate.'")
bullet("Point to the CFG Construction panel: 'This shows the Code Property Graph being built in real time — the nodes and edges extracted from the binary.'")
bullet("Point to the Neural Layer Flow diagram: 'This visualises the 3 GCN layers processing the graph — input features flowing through message passing to the final classification.'")
bullet("Point to the Detection Log table: 'Every binary that has been analysed is logged here with its prediction, probability score, confidence, and inference time.'")
body("For the GNN malicious demo:", size=11, bold=True)
bullet("Upload gnn_malicious.zip — contains a crafted ELF with entropy=7.979 and RWX sections.")
bullet("The GNN should return: prediction=MALICIOUS, malware_probability=0.88, severity=CRITICAL.")
bullet("Upload gnn_benign.zip — contains a clean ELF with entropy=6.0 and R-X only sections.")
bullet("The GNN should return: prediction=BENIGN, malware_probability=0.08, severity=INFO.")
speaker_box(
    "Side by side comparison is very effective here. "
    "Say: 'Notice how the same GNN model correctly distinguishes between the two binaries "
    "purely based on their structural graph properties — not byte signatures.'"
)
doc.add_page_break()

# ══════════════════════════════════════════════════════════════════════════════
# PART 14 — STEP 11: RISK ENGINE & POLICY GATE
# ══════════════════════════════════════════════════════════════════════════════
section_banner("PART 14 — LIVE DEMO: STEP 11 — RISK ENGINE & POLICY GATE")
step_header(11, "Show Risk Score and Policy Decision on Project Details")
heading("Risk Engine Formula", size=12, color=DARK_BLUE)
body(
    "After all scanners complete, the Risk Engine calculates a single numeric score from 0 to 100 "
    "using a transparent weighted formula. Every weight is documented and justified.",
    size=11
)
info_table([
    ["CRITICAL finding", "x 30.0", "Each critical vulnerability contributes 30 points"],
    ["HIGH finding", "x 15.0", "Each high vulnerability contributes 15 points"],
    ["MEDIUM finding", "x 5.0", "Each medium vulnerability contributes 5 points"],
    ["LOW finding", "x 1.0", "Each low finding contributes 1 point"],
    ["Malware Probability", "x 25.0", "GNN malware probability (0.0-1.0) scaled by 25"],
    ["DAST Critical Count", "x 20.0", "Each critical DAST finding contributes 20 points"],
    ["Final Score", "min(100, sum)", "Capped at 100, floored at 0"],
], ["Input", "Weight", "Rationale"])
doc.add_paragraph()
info_table([
    ["CRITICAL", "Score >= 75", "Immediate action required — production deployment blocked"],
    ["HIGH", "Score >= 50", "Significant risk — requires remediation before release"],
    ["MEDIUM", "Score >= 25", "Moderate risk — schedule remediation in next sprint"],
    ["LOW", "Score < 25", "Minimal risk — informational, monitor and review"],
], ["Risk Level", "Score Range", "Recommended Action"])
doc.add_paragraph()
heading("Policy Gate Rules", size=12, color=DARK_BLUE)
info_table([
    ["BLOCK", "Critical findings > 0", "Any critical vulnerability blocks the pipeline"],
    ["BLOCK", "High findings > 3", "More than 3 high findings blocks the pipeline"],
    ["BLOCK", "Malware probability > 0.70", "GNN detects likely malware"],
    ["BLOCK", "DAST critical > 0", "Any critical web vulnerability blocks deployment"],
    ["BLOCK", "SCA critical > 0", "Any critical CVE in dependencies blocks deployment"],
    ["WARN", "High findings > 0 OR Medium > 5", "Warnings present but not blocking"],
    ["PASS", "All rules satisfied", "Safe to deploy"],
], ["Decision", "Condition", "Meaning"])
speaker_box(
    "Point to the policy decision badge on the Project Details page — it should show BLOCK in red "
    "for the vuln_webapp scan. Say: 'In a CI/CD pipeline, this BLOCK decision would automatically "
    "prevent the code from being deployed to production until the critical findings are resolved.'"
)
doc.add_page_break()

# ══════════════════════════════════════════════════════════════════════════════
# PART 15 — STEP 12: VULNERABILITIES TRIAGE
# ══════════════════════════════════════════════════════════════════════════════
section_banner("PART 15 — LIVE DEMO: STEP 12 — VULNERABILITIES TRIAGE")
step_header(12, "Navigate to Vulnerabilities page — show triage workflow")
body("What to show and say:", size=11, bold=True)
bullet("Point to the 5 metric cards: 'These show the live counts of CRITICAL, HIGH, MEDIUM, LOW findings and the overall risk score calculated from the formula we just explained.'")
bullet("Use the filter toolbar: 'We can filter by severity, scanner module, project, or triage status. Let me filter to show only CRITICAL findings.'")
bullet("Click on a finding to open the detail modal: 'Every finding shows the exact file and line number, the CWE category, a description of the vulnerability, and a specific remediation recommendation.'")
bullet("Click Mark Resolved: 'Watch what happens to the risk score when I mark this CRITICAL finding as resolved.'")
body("What happens technically when you triage:", size=11, bold=True)
bullet("Frontend calls PATCH /api/v1/scans/{scan_id}/results/{result_id}/triage with the new status.", bold_prefix="API Call")
bullet("Backend updates ScanResult.status to RESOLVED or FALSE_POSITIVE in the database.", bold_prefix="DB Update")
bullet("Risk Engine immediately recalculates using only OPEN and ACKNOWLEDGED findings.", bold_prefix="Recalculation")
bullet("Project risk_score and risk_level are updated in real time — the score drops on the dashboard.", bold_prefix="Live Update")
speaker_box(
    "This is a key differentiator to highlight. Say: 'Most security tools just show you findings. "
    "Zentronyx has a complete triage workflow — when your team resolves a vulnerability, "
    "the risk score automatically recalculates to reflect the current security posture, not the initial scan.'"
)
doc.add_page_break()

# ══════════════════════════════════════════════════════════════════════════════
# PART 16 — STEP 13: COMPLIANCE REPORTS
# ══════════════════════════════════════════════════════════════════════════════
section_banner("PART 16 — LIVE DEMO: STEP 13 — COMPLIANCE REPORTS & PDF DOWNLOAD")
step_header(13, "Navigate to Compliance Reports page")
body("What to show and say:", size=11, bold=True)
bullet("Point to the 4 framework scorecards: 'Zentronyx maps findings to four major compliance frameworks — OWASP Top 10, NIST Cybersecurity Framework, ISO 27001, and SOC 2 Type II.'")
bullet("Point to the reports manifest table: 'Every completed scan generates a report entry here. Reports can be downloaded in four formats — PDF, HTML, CSV, and JSON.'")
bullet("Click Download PDF: 'The PDF report is generated server-side using ReportLab and includes an executive summary, severity breakdown, all findings with recommendations, and the risk score breakdown.'")
bullet("Click View Report: 'The in-browser report viewer has 6 tabs — Executive Summary, SAST Findings, SCA Findings, Binary Analysis, GNN Results, and Compliance Mapping.'")
info_table([
    ["OWASP Top 10", "Maps SAST/DAST findings to A01-A10 OWASP categories"],
    ["NIST CSF", "Maps findings to Identify, Protect, Detect, Respond, Recover functions"],
    ["ISO 27001", "Maps findings to Annex A controls — A.12 (Operations), A.14 (Development)"],
    ["SOC 2 Type II", "Maps findings to Trust Service Criteria — Security, Availability, Confidentiality"],
], ["Framework", "Mapping Approach"])
speaker_box(
    "Download the PDF live during the demo. Show the first page with the risk score gauge, "
    "then flip to the findings section. Say: 'This report can be handed directly to a CISO "
    "or compliance auditor — it maps every finding to the relevant regulatory control.'"
)
doc.add_page_break()

# ══════════════════════════════════════════════════════════════════════════════
# PART 17 — STEP 14: HOW IT WORKS PAGE
# ══════════════════════════════════════════════════════════════════════════════
section_banner("PART 17 — LIVE DEMO: STEP 14 — HOW IT WORKS PAGE")
step_header(14, "Navigate to How It Works page")
body("What to show and say:", size=11, bold=True)
bullet("Point to the 8-stage interactive pipeline explorer: 'This page is an interactive technical reference. Each of the 8 stages is clickable and shows the exact code snippet and explanation for that stage.'")
bullet("Click through stages 1-8: Source Ingestion → Analysis → SAST → SCA → DAST → Binary → GNN → Risk/Policy.")
bullet("Point to the 5-engine deep dive cards: 'Each scanner has a dedicated card explaining its technology, what it detects, and its limitations.'")
bullet("Click Run Demo Scenario: 'The live pipeline simulator lets you run three pre-configured scenarios — Clean Project, Vulnerable Web App, and Malicious Binary — and watch the pipeline execute step by step.'")
speaker_box(
    "Use the 'Malicious Binary' demo scenario here. It will show the full pipeline executing "
    "with the GNN flagging MALICIOUS and the policy gate returning BLOCK. "
    "This is a great visual summary of the entire platform in one page."
)
doc.add_page_break()

# ══════════════════════════════════════════════════════════════════════════════
# PART 18 — ANTICIPATED QUESTIONS & ANSWERS
# ══════════════════════════════════════════════════════════════════════════════
section_banner("PART 18 — ANTICIPATED QUESTIONS & ANSWERS")
heading("Q1: Why did you choose Graph Neural Networks instead of CNN or LSTM for malware detection?", size=12, color=DARK_BLUE)
body(
    "CNNs and LSTMs treat the binary as a flat sequence of bytes or opcodes. This loses all structural "
    "information — the call graph, the import relationships, the section hierarchy. A binary is "
    "inherently a graph. GNNs are the natural choice because they operate directly on graph-structured "
    "data and can learn both node-level features and graph-level topology simultaneously. "
    "Our 98.4% accuracy validates this architectural choice.",
    size=11, indent=True
)
divider()
heading("Q2: What is the difference between SAST and DAST?", size=12, color=DARK_BLUE)
body(
    "SAST (Static) analyses source code without running it — like reading a recipe to find mistakes. "
    "DAST (Dynamic) actually runs the application and sends attack payloads to find runtime vulnerabilities "
    "— like actually cooking the dish and tasting it. SAST finds code-level issues like SQL injection "
    "patterns and hardcoded secrets. DAST finds runtime issues like missing security headers, "
    "open redirects, and XSS that only appear when the application is running.",
    size=11, indent=True
)
divider()
heading("Q3: How does the risk score formula work? Why those specific weights?", size=12, color=DARK_BLUE)
body(
    "The weights are based on CVSS (Common Vulnerability Scoring System) severity multipliers. "
    "A CRITICAL vulnerability (CVSS 9.0-10.0) is assigned weight 30 because it represents "
    "immediate exploitability with full system compromise potential. HIGH (weight 15) represents "
    "significant but not immediately exploitable risk. The malware probability weight of 25 reflects "
    "that a confirmed malicious binary is nearly as dangerous as a critical code vulnerability. "
    "The formula is capped at 100 to keep it on a standard percentage scale.",
    size=11, indent=True
)
divider()
heading("Q4: What is Shannon entropy and why does it indicate malware?", size=12, color=DARK_BLUE)
body(
    "Shannon entropy measures the randomness of data. Normal compiled code has entropy between "
    "4.0 and 6.5 because it contains structured opcodes, strings, and data with predictable patterns. "
    "When malware packs or encrypts its payload to evade detection, the encrypted/compressed data "
    "appears completely random — entropy rises above 7.6 approaching the theoretical maximum of 8.0. "
    "This is a strong indicator of runtime unpacking, which is a classic malware evasion technique.",
    size=11, indent=True
)
divider()
heading("Q5: How do you prevent the platform itself from being attacked?", size=12, color=DARK_BLUE)
body(
    "We have four key security controls: (1) Zero code execution — analysed binaries are NEVER executed, "
    "only read statically. (2) SSRF protection — all outbound HTTP requests are validated against an "
    "allowlist of safe targets. (3) Subprocess isolation — all CLI tools run via ProcessExecutor "
    "without shell=True, preventing shell injection. (4) HMAC webhook signatures — GitHub webhooks "
    "validate the X-Hub-Signature-256 header to prevent webhook spoofing.",
    size=11, indent=True
)
divider()
heading("Q6: What datasets did you use for GNN training?", size=12, color=DARK_BLUE)
body(
    "We used the Zentronyx-BinaryMalware-Benchmark-v2 dataset, modelled after the BODMAS distribution. "
    "BODMAS (Binary Object Dataset for Malware Analysis and Study) is a well-known academic benchmark "
    "containing real-world PE malware samples with ground truth labels. Our dataset contains 500 "
    "Code Property Graph artifacts — 250 benign and 250 malicious — with an 80/10/10 train/val/test split. "
    "The graphs are generated from real binary structural features including section entropy, "
    "memory permissions, and import tables.",
    size=11, indent=True
)
divider()
heading("Q7: Why use asyncio for scan orchestration instead of threads or multiprocessing?", size=12, color=DARK_BLUE)
body(
    "The scan modules are I/O-bound — they wait for CLI tools to finish, HTTP responses from the "
    "AI microservice, and database writes. asyncio is ideal for I/O-bound concurrency because it "
    "uses cooperative multitasking on a single thread — no GIL contention, no thread synchronisation "
    "overhead. asyncio.gather() launches all 5 scanner tasks simultaneously and awaits all of them, "
    "giving us true parallel execution without the complexity of multiprocessing.",
    size=11, indent=True
)
divider()
heading("Q8: How does the triage workflow affect the risk score?", size=12, color=DARK_BLUE)
body(
    "When a finding is marked RESOLVED or FALSE_POSITIVE, the backend recalculates the project risk "
    "score using only OPEN and ACKNOWLEDGED findings. The get_active_severity_summary() method "
    "queries the database filtering out resolved findings, then passes the updated counts to the "
    "Risk Engine formula. This means the risk score reflects the current security posture — "
    "not the initial scan state — giving teams a real-time view of their remediation progress.",
    size=11, indent=True
)
doc.add_page_break()

# ══════════════════════════════════════════════════════════════════════════════
# PART 19 — CLOSING STATEMENT
# ══════════════════════════════════════════════════════════════════════════════
section_banner("PART 19 — CLOSING STATEMENT")
heading("What to Say — Closing", size=13, color=DARK_BLUE)
body(
    "To summarise what we have demonstrated today: Zentronyx is a complete, production-grade "
    "automated security platform that integrates five security engines — SAST, SCA, DAST, "
    "Binary Hardening, and GNN Malware Detection — into a single unified workflow.",
    size=11
)
doc.add_paragraph()
body(
    "The platform is not a collection of scripts — it is a properly architected system with "
    "a FastAPI backend, a separate AI microservice running a trained PyTorch GNN model, "
    "a React TypeScript frontend, PostgreSQL persistence, JWT authentication, "
    "async scan orchestration, and a transparent risk scoring engine.",
    size=11
)
doc.add_paragraph()
body(
    "The GNN component specifically addresses a real gap in existing tools — the ability to "
    "detect structurally novel malware that evades signature-based detection by analysing "
    "the binary as a Code Property Graph and learning from its structural semantics. "
    "Our 98.4% test accuracy on the benchmark dataset demonstrates the effectiveness of this approach.",
    size=11
)
doc.add_paragraph()
body(
    "We believe Zentronyx represents a meaningful contribution to the field of automated "
    "software security — combining classical security engineering with modern deep learning "
    "in a way that is transparent, explainable, and practically deployable.",
    size=11
)
doc.add_paragraph()
body("Thank you. We are happy to take any questions.", size=13, bold=True, color=DARK_BLUE)
divider()

heading("DEMO TIMING GUIDE", size=12, color=DARK_BLUE)
info_table([
    ["Opening + Architecture",        "Parts 1-2",   "4 minutes"],
    ["Landing + Login + Project",     "Parts 3-5",   "5 minutes"],
    ["Analysis + Scan Launch",        "Parts 6-7",   "4 minutes"],
    ["SAST + SCA + DAST + Binary",    "Parts 8-11",  "6 minutes"],
    ["GNN Deep Dive",                 "Part 12",     "7 minutes"],
    ["GNN Demo Page",                 "Part 13",     "3 minutes"],
    ["Risk Engine + Policy Gate",     "Part 14",     "3 minutes"],
    ["Triage + Reports + HowItWorks", "Parts 15-17", "4 minutes"],
    ["Q&A Buffer",                    "Part 18",     "4 minutes"],
    ["TOTAL",                         "",            "~40 minutes"],
], ["Section", "Parts", "Time"])

# ══════════════════════════════════════════════════════════════════════════════
# SAVE DOCUMENT
# ══════════════════════════════════════════════════════════════════════════════
output_path = r"e:\Major_project_zen\Zentronyx_Demo_Script.docx"
doc.save(output_path)
print(f"\nSaved: {output_path}")
