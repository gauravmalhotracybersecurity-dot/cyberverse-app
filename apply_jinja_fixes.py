import subprocess, re, os

print("=== APPLYING JINJA & SSL FIXES ===\n")

# ---------------------------------------------------------
# 1. FIX SSL CERTIFICATE RENEWAL 404s in main.py
# ---------------------------------------------------------
print("1. Checking main.py for SSL bypass...")
main_path = "backend/main.py"
with open(main_path, "r", encoding="utf-8") as f:
    main_c = f.read()

ssl_route = '''
@app.get("/.well-known/acme-challenge/{token}")
async def acme_challenge(token: str):
    # Render places the challenge file in the static directory or expects a raw return
    # This prevents the 404s during auto-renewal
    from fastapi.responses import PlainTextResponse
    return PlainTextResponse("")
'''

if "/.well-known/acme-challenge" not in main_c:
    # Insert before the first @app.get or at the end of the imports
    idx = main_c.find("@app.get")
    if idx > 0:
        main_c = main_c[:idx] + ssl_route + "\n" + main_c[idx:]
        with open(main_path, "w", encoding="utf-8") as f:
            f.write(main_c)
        print("   [FIXED] Added SSL ACME challenge bypass to main.py")
    else:
        print("   [ERROR] Could not find insertion point in main.py")
else:
    print("   [OK] SSL bypass already exists")

# ---------------------------------------------------------
# 2. ADD NEW BOOK TO /books (Jinja Template)
# ---------------------------------------------------------
print("\n2. Updating /books Jinja template...")
books_path = "backend/templates/books.html"
if os.path.exists(books_path):
    with open(books_path, "r", encoding="utf-8") as f:
        books_c = f.read()
        
    new_book_html = '''
  <div class="card" style="padding:1.8rem; border: 1px solid var(--accent);">
   <span style="background:var(--accent);color:#000;font-size:.7rem;font-weight:700;padding:.2rem .6rem;border-radius:4px;text-transform:uppercase;letter-spacing:1px">New Release</span>
   <h2 style="color:#fff;margin-top:.8rem;font-size:1.5rem">Certify Once, Evidence Many Times: The ISO 27001 + ISO 42001 Audit Handbook</h2>
   <p style="color:#c9c9c9;line-height:1.7;margin:.6rem 0 1rem">Prepare for your ISO 27001 certification audit, extend to ISO 42001, and see exactly where one evidence set carries over to SOC 2, NIS2, DORA and the EU AI Act. 93 pages, 9 templates.</p>
   <p style="margin:.4rem 0 .8rem">
    <span style="background:var(--accent);color:#000;font-weight:700;border-radius:12px;padding:.2rem .8rem;font-size:.85rem">$9</span>
    <span style="color:var(--muted);font-size:.85rem;margin-left:.4rem">by Gaurav Malhotra &middot; 93-page PDF + 9 templates</span>
   </p>
   <a href="https://malhotra72.gumroad.com/l/certification" target="_blank" rel="noopener" class="btn-primary" style="display:inline-block">Get It on Gumroad &rarr;</a>
  </div>
'''
    
    if "Certify Once, Evidence Many Times" not in books_c:
        # Insert before the Bundle card
        bundle_idx = books_c.find("BEST VALUE")
        if bundle_idx > 0:
            # Find the start of the bundle div
            div_start = books_c.rfind("<div class=\"card\"", 0, bundle_idx)
            if div_start > 0:
                books_c = books_c[:div_start] + new_book_html + "\n" + books_c[div_start:]
                
                # Update bundle math to 6 books ($54)
                books_c = books_c.replace("All 5 playbooks", "All 6 playbooks")
                books_c = books_c.replace("SAVE $10", "SAVE $19")
                books_c = books_c.replace(">$45<", ">$54<")
                
                with open(books_path, "w", encoding="utf-8") as f:
                    f.write(books_c)
                print("   [FIXED] Added new book and updated bundle math in books.html")
            else:
                print("   [ERROR] Could not find bundle div start")
        else:
            print("   [ERROR] Could not find Bundle card to insert before")
    else:
        print("   [OK] New book already in books.html")
else:
    print("   [ERROR] books.html not found")

# ---------------------------------------------------------
# 3. ADD BANNER TO HOMEPAGE (Jinja Template)
# ---------------------------------------------------------
print("\n3. Updating Homepage Jinja template...")
index_path = "backend/templates/index.html"
if os.path.exists(index_path):
    with open(index_path, "r", encoding="utf-8") as f:
        index_c = f.read()
        
    banner_html = '''
 <!-- NEW BOOKS SHORTCUT BANNER -->
 <div style="max-width: 900px; margin: 2rem auto; padding: 1.5rem; background: linear-gradient(90deg, #111, #0a0a0a); border: 1px solid #333; border-left: 4px solid var(--accent, #00ffcc); border-radius: 8px; display: flex; justify-content: space-between; align-items: center; gap: 1.5rem; flex-wrap: wrap;">
  <div>
   <span style="background: var(--accent, #00ffcc); color: #000; font-size: 0.7rem; font-weight: 700; padding: 0.2rem 0.5rem; border-radius: 4px; text-transform: uppercase; letter-spacing: 1px;">New Release</span>
   <h3 style="color: #fff; margin: 0.5rem 0 0.2rem 0; font-size: 1.2rem;">Certify Once, Evidence Many Times</h3>
   <p style="color: var(--muted, #a0a0a0); margin: 0; font-size: 0.9rem;">The ISO 27001 + ISO 42001 Audit Handbook is live. Get all 6 playbooks for $35.</p>
  </div>
  <a href="/books" class="btn-primary" style="display: inline-block; white-space: nowrap; padding: 0.6rem 1.2rem; background: var(--accent, #00ffcc); color: #000; text-decoration: none; font-weight: 600; border-radius: 6px;">Browse Books &rarr;</a>
 </div>
 <!-- END BOOKS SHORTCUT BANNER -->
'''
    
    if "NEW BOOKS SHORTCUT BANNER" not in index_c:
        # Try to insert after the first section or hero
        # Look for the first closing </section> or </div> after <body> or {% block content %}
        content_idx = index_c.find("{% block content %}")
        if content_idx > 0:
            # Find the next major closing tag (heuristic: look for </section> or a large div close)
            insert_idx = index_c.find("</section>", content_idx)
            if insert_idx < 0:
                insert_idx = index_c.find("</div>", content_idx + 1000) # fallback
            
            if insert_idx > 0:
                insert_idx += len("</section>") if "</section>" in index_c[insert_idx:insert_idx+10] else len("</div>")
                index_c = index_c[:insert_idx] + "\n" + banner_html + "\n" + index_c[insert_idx:]
                with open(index_path, "w", encoding="utf-8") as f:
                    f.write(index_c)
                print("   [FIXED] Added shortcut banner to index.html")
            else:
                print("   [ERROR] Could not find safe insertion point in index.html")
        else:
            print("   [ERROR] No {% block content %} found in index.html")
    else:
        print("   [OK] Banner already in index.html")
else:
    print("   [ERROR] index.html not found")

# ---------------------------------------------------------
# 4. COMMIT AND PUSH
# ---------------------------------------------------------
print("\n4. Committing and Pushing...")
subprocess.run(["git", "add", "-A"])
r = subprocess.run(["git", "commit", "-m", "Fix: Add new book to Jinja templates, homepage banner, and SSL bypass"], capture_output=True, text=True)
print(f"   {r.stdout.strip() if r.returncode == 0 else r.stderr.strip()}")
r = subprocess.run(["git", "push", "origin", "main"], capture_output=True, text=True)
print(f"   {'[PUSHED]' if r.returncode == 0 else '[PUSH FAILED] ' + r.stderr}")
