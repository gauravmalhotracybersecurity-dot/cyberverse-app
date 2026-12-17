import subprocess, re, urllib.request

print("=== DIAGNOSE + FIX EMBEDDED PDF ===\n")

# 1. DIAGNOSIS: what does the live books page iframe point to, and what headers does the PDF send?
req = urllib.request.Request("https://grcwithgaurav.com/books", headers={"User-Agent": "Mozilla/5.0"})
h = urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "ignore")
m = re.search(r'<iframe src="([^"]+)"', h)
print(f"Live iframe src: {m.group(1) if m else 'NOT FOUND'}\n")

pdf_url = "https://grcwithgaurav.com/static/samples/Breaking_Into_GRC_Sample_v4.pdf"
req2 = urllib.request.Request(pdf_url, headers={"User-Agent": "Mozilla/5.0"})
resp2 = urllib.request.urlopen(req2, timeout=25)
print("PDF response headers:")
for k, v in resp2.getheaders():
    if k.lower() in ("content-type", "x-frame-options", "content-security-policy", "content-disposition"):
        print(f"  {k}: {v}")
print()

# 2. FIX: replace the native iframe with Google Docs Viewer + fallback button
books_path = "backend/templates/books.html"
c = open(books_path, encoding="utf-8").read()

# Build the Google Docs viewer URL (URL-encode the pdf path)
import urllib.parse
gview = "https://docs.google.com/viewer?url=" + urllib.parse.quote(pdf_url, safe="") + "&embedded=true"

# Replace any iframe whose src is a /static/samples/*.pdf with the Google viewer
pattern = r'<iframe src="/static/samples/[^"]+\.pdf"([^>]*)></iframe>'
new_iframe = f'<iframe src="{gview}"\\1></iframe>'
c2, n = re.subn(pattern, new_iframe, c)

if n == 0:
    # Fallback: maybe the iframe src was already changed; just force-replace the viewer div contents
    print("[WARN] native-iframe pattern not found; attempting generic iframe swap")
    c2 = re.sub(r'(<iframe src=")[^"]*static/samples[^"]*("[^>]*></iframe>)', r'\1' + gview + r'\2', c)
    n = 1 if gview in c2 else 0

# Add a fallback "Open in new tab" button right after the viewer container if not present
if "Open Sample in New Tab" not in c2:
    fallback = '''
   <p style="text-align:center;margin-top:.8rem;font-size:.85rem;color:var(--muted)">
     Not loading? <a href="/static/samples/Breaking_Into_GRC_Sample_v4.pdf" target="_blank" style="color:var(--accent);font-weight:600">Open Sample in New Tab &rarr;</a>
   </p>'''
    # insert after the closing div of the 600px viewer container
    c2 = c2.replace('title="Breaking Into GRC Sample Chapter"></iframe>\n  </div>',
                    'title="Breaking Into GRC Sample Chapter"></iframe>' + fallback + '\n  </div>', 1)

open(books_path, "w", encoding="utf-8").write(c2)
print(f"[FIXED] Swapped {n} iframe(s) to Google Docs Viewer + added fallback button")

# 3. Commit + push
subprocess.run(["git", "add", "-A"])
r = subprocess.run(["git", "commit", "-m", "Fix: embed sample via Google Docs Viewer for cross-browser reliability"], capture_output=True, text=True)
print(f"[COMMIT] {r.stdout.strip() if r.returncode == 0 else r.stderr.strip()}")
r = subprocess.run(["git", "push", "origin", "main"], capture_output=True, text=True)
print(f"[PUSHED]" if r.returncode == 0 else f"[PUSH FAILED] {r.stderr}")
