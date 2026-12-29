# make_artifact.py BUILT_DIR REPO OUT : a stand-alone copy for claude.ai (fonts inside the page, links go to the project website)
import base64, sys, shutil, re
B, R, O = sys.argv[1:4]; h = open(B + "/base.html").read()
for f in re.findall(r"url\(\.\./assets/fonts/([^)]+)\)", h): h = h.replace(f"url(../assets/fonts/{f})", "url(data:font/woff2;base64," + base64.b64encode(open(f"{R}/site/assets/fonts/{f}", "rb").read()).decode() + ")")
S = "https://feeding-potential-futures.netlify.app/"
h = h.replace("</title>", '</title>\n<meta name="claude:search" content="A detailed 3D walkthrough of the Feeding Potential Futures crop and food base for Mars and the Moon. Look around from outside, open growth rooms, the harvest robot, the galley and the tanks under the floor, tap any part to see its size and source, walk through it, or take a ten-stop tour. A dark, realistic 3D model; also a virtual tour or digital mock-up.">', 1)
h = h.replace('<a class="bk" href="../drawings.html" aria-label="Back to the drawings">←</a>', "").replace('href="structures.html"', f'href="{S}walkthrough/structures.html"')
h = h.replace('<script type="module" src="base.js"></script>', f'<script>window.FPF_ROOT="{S}"</script><script type="module" src="base.js"></script>')
open(O + "/index.html", "w").write(h); shutil.copy(B + "/base.js", O + "/base.js"); print(len(h))
