import subprocess, re, urllib.request

print("=== REPLACING BROKEN EMBED WITH DOWNLOAD BUTTON ===\n")

# 0. Quick sanity check: is the live PDF actually reachable?
try:
    r = urllib.request.urlopen("https://grcwithgaurav.com/static/samples/Breaking_Into_GRC_Sample_v4.pdf", timeout=20)
    print(f"[OK] Live PDF reachable -> HTTP {r.status}, {r.headers.get('Content-Type')}\n")
except Exception as e:
    print(f"[WARN] Live PDF check failed: {e}\n")

books_path = "backend/templates/books.html"
c = open(books_path, encoding="utf-8").read()

new_block = '''<!-- EMBEDDED SAMPLE PDF VIEWER -->
<div id="grc-sample-viewer" style="margin-top:3rem;margin-bottom:3rem;padding:2rem;background:#0a0a0a;border:1px solid var(--accent);border-radius:12px;text-align:center">
  <h2 style="color:#fff;margin:0 0 .4rem;font-size:1.6rem">📖 Read Chapter 1 — Free Sample</h2>
  <p style="color:var(--muted);margin:0 0 1.5rem;font-size:.95rem">The Introduction plus Chapters 1–3, including the full Transferable-Skills Translation Table. No email required.</p>
  <div style="display:flex;gap:1rem;justify-content:center;flex-wrap:wrap">
    <a href="/static/samples/Breaking_Into_GRC_Sample_v4.pdf?v=4" target="_blank" rel="noopener" class="btn-primary" style="padding:.8rem 1.6rem;border-radius:8px;text-decoration:none">⬇ Download / Read Sample PDF</a>
    <a href="https://malhotra72.gumroad.com/l/GRC" target="_blank" rel="noopener" style="padding:.8rem 1.6rem;border-radius:8px;border:1px solid var(--accent);color:var(--accent);text-decoration:none;font-weight:600">Get the Full Book →</a>
  </div>
  <p style="color:#666;font-size:.8rem;margin-top:1rem">Opens in a new tab · Works on mobile & desktop</p>
</div>
<!-- END EMBEDDED SAMPLE PDF VIEWER -->'''

# 1. Preferred: swap everything between the markers
pattern = r'<!-- EMBEDDED SAMPLE PDF VIEWER -->.*?<!-- END EMBEDDED SAMPLE PDF VIEWER -->'
if re.search(pattern, c, re.DOTALL):
    c = re.sub(pattern, new_block, c, flags=re.DOTALL)
    print("[FIXED] Replaced embed block with download button")
else:
    # 2. Fallback: strip any sample iframe + collapse the 600px box, then append button block
    c = re.sub(r'\s*<iframe[^>]*static/samples[^>]*></iframe>', '', c)
    c = re.sub(r'\s*<iframe[^>]*docs\.google[^>]*></iframe>', '', c)
    c = re.sub(r'<div style="width:100%;\s*height:600px;[^"]*">\s*</div>', '', c)
    if "Read Chapter 1 — Free Sample" not in c:
        c = c.replace('<div style="display:grid;gap:1.5rem;margin-top:2.5rem">',
                      new_block + '\n <div style="display:grid;gap:1.5rem;margin-top:2.5rem">', 1)
    print("[FIXED] Fallback path: removed iframe, inserted button block")

open(books_path, "w", encoding="utf-8").write(c)

# 3. Commit + push
subprocess.run(["git", "add", "-A"])
r = subprocess.run(["git", "commit", "-m", "UX: replace broken sample embed with reliable download button"], capture_output=True, text=True)
print(f"[COMMIT] {r.stdout.strip() if r.returncode == 0 else r.stderr.strip()}")
r = subprocess.run(["git", "push", "origin", "main"], capture_output=True, text=True)
print("[PUSHED]" if r.returncode == 0 else f"[PUSH FAILED] {r.stderr}")
