#!/bin/sh
# The PDF of the working theory is only ever built from GRUT_WORKING_THEORY.md. Never edit it, and rebuild it with every change of the text.
#   sh books/build_pdf.sh               builds GRUT_WORKING_THEORY.pdf
#   sh books/build_pdf.sh check         says whether that PDF was built from the present text. Fails if not
#   BOOK=GRUT_TEXTBOOK sh books/build_pdf.sh [check]    the same for the textbook
# The title page carries a fingerprint of the text and the styling. The check compares it with the files.
# Building needs pandoc, Node with Playwright and Chromium, and the Latin Modern fonts (Debian: fonts-lmodern). Checking needs pdftotext.
set -e
cd "$(dirname "$0")"; name=${BOOK:-GRUT_WORKING_THEORY}; md=$name.md; pdf=$name.pdf
css=print.css; depth=3; if [ -f $name.css ]; then css="$css $name.css"; depth=2; fi
mark=$(cat $md $css | sha256sum | cut -c1-16)
if [ "$1" = check ]; then
  if pdftotext -l 1 $pdf - | grep -q "$mark"; then echo "in step: $pdf was built from the present text ($mark)"; exit 0; fi
  echo "OUT OF STEP: $pdf was not built from the present text ($mark). Run sh books/build_pdf.sh"; exit 1
fi
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
{ echo '<style>'; cat $css; echo '</style>'; } > "$tmp/style.html"
# pictures come from this repository, at the version the text names
raw=https://raw.githubusercontent.com/ryangrvr/TestingGRUT
grep -oE "$raw/[0-9a-f]{40}/[^)]*" $md | sort -u | while read -r u; do r=${u#"$raw"/}; mkdir -p "$tmp/$(dirname "$r")"; git show "${r%%/*}:${r#*/}" > "$tmp/$r"; done
sed "s#$raw/#$tmp/#g" $md > "$tmp/book.md"
[ -d textbook_figures ] && cp -r textbook_figures "$tmp/"   # the pictures of the textbook lie beside it
pandoc -s --toc --toc-depth=$depth --mathml --section-divs -f markdown -H "$tmp/style.html" "$tmp/book.md" -o "$tmp/book.html"
node -e '
const {chromium}=require("playwright");(async()=>{const [page_,out,mark,name]=process.argv.slice(1);const b=await chromium.launch();const p=await b.newPage();
await p.goto("file://"+page_);await p.evaluate(()=>document.fonts.ready);
const lost=await p.evaluate(()=>[...document.images].filter(i=>!i.naturalWidth).map(i=>i.src));if(lost.length)throw Error("missing pictures: "+lost);
await p.evaluate(([m,n])=>{const e=document.createElement("p");e.className="date";e.textContent="Built from "+n+".md · text fingerprint "+m;document.querySelector("#title-block-header").append(e)},[mark,name]);
if(name.startsWith("GRUT_V"))await p.evaluate(()=>{ // brackets: as small as they can be around plain symbols, and really large where the text asks for it
  for(const m of document.querySelectorAll("mo[minsize]")){const z=m.getAttribute("minsize");if(/^[0-9.]+$/.test(z)){m.setAttribute("minsize",z+"em");m.setAttribute("maxsize",z+"em");m.setAttribute("stretchy","true");m.setAttribute("symmetric","true")}}
  for(const m of document.querySelectorAll("section[id^=part-v\\.] mo[stretchy=true]:not([minsize])")){const r=m.parentElement,e=parseFloat(getComputedStyle(m).fontSize);if(![...r.querySelectorAll("mfrac,mtable,munderover,msqrt,msubsup")].length&&r.getBoundingClientRect().height<1.75*e){const q=document.createElementNS("http://www.w3.org/1998/Math/MathML","mi");q.setAttribute("mathvariant","normal");q.textContent=m.textContent;m.replaceWith(q)}}});
await p.pdf({path:out,preferCSSPageSize:true,printBackground:true,outline:true,tagged:true});await b.close()})().catch(e=>{console.error(e);process.exit(1)})' "$tmp/book.html" $pdf "$mark" "$name"
sh ./build_pdf.sh check
