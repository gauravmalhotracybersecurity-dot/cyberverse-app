import subprocess, os

print("=== EMBEDDING SAMPLE PDF ON WEBSITE ===\n")

books_path = "backend/templates/books.html"
if os.path.exists(books_path):
    with open(books_path, "r", encoding="utf-8") as f:
        c = f.read()

    # 1. Update the "Read Chapter 1 Free" button to scroll to the viewer instead of opening a modal
    old_btn_logic = 'onclick="document.getElementById(\'sample-modal\').style.display=\'flex\'"'
    new_btn_logic = 'onclick="document.getElementById(\'grc-sample-viewer\').scrollIntoView({behavior: \'smooth\'})"'
    
    if old_btn_logic in c:
        c = c.replace(old_btn_logic, new_btn_logic)
        print("[FIXED] Updated sample button to scroll to embedded viewer")
        
        # Remove the old popup modal HTML to clean up the code
        modal_start = c.find("<!-- Simple Email Modal for Sample -->")
        if modal_start > 0:
            modal_end = c.find("</script>", modal_start) + len("</script>")
            c = c[:modal_start] + c[modal_end:]
            print("[CLEANED] Removed old popup modal")
    else:
        print("[SKIP] Button logic already updated or not found")

    # 2. Inject the Embedded PDF Viewer right before the first book card
    viewer_html = '''
 <!-- EMBEDDED SAMPLE PDF VIEWER -->
 <div id="grc-sample-viewer" style="margin-top: 3rem; margin-bottom: 3rem; padding: 2rem; background: #0a0a0a; border: 1px solid var(--accent); border-radius: 12px;">
  <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:1rem; flex-wrap:wrap; gap:1rem;">
   <div>
    <h2 style="color:#fff; margin:0; font-size:1.5rem;">📖 Read Chapter 1 Free</h2>
    <p style="color:var(--muted); margin:0.2rem 0 0; font-size:0.9rem;">No email required. Read the exact framework used to transition into GRC.</p>
   </div>
   <a href="https://malhotra72.gumroad.com/l/GRC" target="_blank" class="btn-primary" style="padding:0.5rem 1rem; font-size:0.9rem;">Get the Full Book &rarr;</a>
  </div>
  <div style="width:100%; height:600px; border-radius:8px; overflow:hidden; border:1px solid #333;">
   <iframe src="/static/samples/Breaking_Into_GRC_Sample_v4.pdf" style="width:100%; height:100%; border:none;" title="Breaking Into GRC Sample Chapter"></iframe>
  </div>
 </div>
 <!-- END EMBEDDED SAMPLE PDF VIEWER -->
'''

    if "grc-sample-viewer" not in c:
        # Find the start of the books grid
        grid_idx = c.find('<div style="display:grid;gap:1.5rem;margin-top:2.5rem">')
        if grid_idx > 0:
            # Insert right after the grid opening tag
            insert_pos = grid_idx + len('<div style="display:grid;gap:1.5rem;margin-top:2.5rem">')
            c = c[:insert_pos] + "\n" + viewer_html + "\n" + c[insert_pos:]
            print("[ADDED] Embedded PDF viewer to books.html")
        else:
            print("[ERROR] Could not find books grid to insert viewer")
    else:
        print("[SKIP] Embedded viewer already exists")

    with open(books_path, "w", encoding="utf-8") as f:
        f.write(c)
else:
    print("[ERROR] books.html not found")

# Commit and push
subprocess.run(["git", "add", "-A"])
r = subprocess.run(["git", "commit", "-m", "UX: Embed sample PDF viewer directly on /books page"], capture_output=True, text=True)
print(f"\n[COMMIT] {r.stdout.strip() if r.returncode == 0 else r.stderr.strip()}")
r = subprocess.run(["git", "push", "origin", "main"], capture_output=True, text=True)
print(f"[PUSHED]" if r.returncode == 0 else f"[PUSH FAILED] {r.stderr}")
