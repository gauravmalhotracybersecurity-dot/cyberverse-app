import subprocess, os, re

print("=== DIAGNOSING AND FIXING EMBEDDED PDF ===\n")

# 1. Check what PDF files actually exist
samples_dir = "backend/static/samples"
if os.path.exists(samples_dir):
    files = os.listdir(samples_dir)
    print(f"Files found in {samples_dir}:")
    for f in files:
        if f.endswith(".pdf"):
            print(f"  - {f}")
else:
    print(f"[ERROR] Directory {samples_dir} does not exist!")

# 2. Determine the correct PDF filename
target_pdf = None
if "Breaking_Into_GRC_Sample_v4.pdf" in files:
    target_pdf = "Breaking_Into_GRC_Sample_v4.pdf"
elif "Breaking_Into_GRC_Sample_v3.pdf" in files:
    target_pdf = "Breaking_Into_GRC_Sample_v3.pdf"
elif "Breaking_Into_GRC_Sample.pdf" in files:
    target_pdf = "Breaking_Into_GRC_Sample.pdf"

if not target_pdf:
    print("[ERROR] No sample PDF found in the static/samples folder!")
else:
    print(f"\n[TARGET] Using PDF: {target_pdf}")

    # 3. Update books.html iframe src
    books_path = "backend/templates/books.html"
    with open(books_path, "r", encoding="utf-8") as f:
        c = f.read()

    # Find the iframe tag and replace the src
    # Pattern matches: <iframe src="/static/samples/ANYTHING.pdf"
    pattern = r'<iframe src="/static/samples/[^"]+\.pdf"'
    replacement = f'<iframe src="/static/samples/{target_pdf}?v=123"'
    
    if re.search(pattern, c):
        new_c = re.sub(pattern, replacement, c)
        if new_c != c:
            with open(books_path, "w", encoding="utf-8") as f:
                f.write(new_c)
            print(f"[FIXED] Updated iframe src to /static/samples/{target_pdf}?v=123")
        else:
            print("[OK] Iframe src is already correct")
    else:
        print("[ERROR] Could not find iframe tag in books.html")

# 4. Commit and push
print("\nCommitting and Pushing...")
subprocess.run(["git", "add", "-A"])
r = subprocess.run(["git", "commit", "-m", "Fix: Correct embedded PDF iframe path and add cache-buster"], capture_output=True, text=True)
print(f"[COMMIT] {r.stdout.strip() if r.returncode == 0 else r.stderr.strip()}")
r = subprocess.run(["git", "push", "origin", "main"], capture_output=True, text=True)
print(f"[PUSHED]" if r.returncode == 0 else f"[PUSH FAILED] {r.stderr}")
