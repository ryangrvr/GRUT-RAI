"""Builds the release from one frozen commit of TestingGRUT, and nothing else.   python tools/assemble.py <TestingGRUT checkout> [commit] [commit of the paper]
Takes the page GRUT.md as THEORY.md (links to other pages become fixed links to that commit), every program that the checker whole.py needs, with its data, and the textbook as a PDF. Writes MANIFEST.json."""
import sys,os,re,ast,json,hashlib,subprocess
repo=sys.argv[1];commit=sys.argv[2] if len(sys.argv)>2 else '05900a23';out=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));D='research/reality_framework/zero_and_one_20261230'
git=lambda *a:subprocess.run(['git','-C',repo,*a],capture_output=True,check=True).stdout
full=git('rev-parse',commit).decode().strip();web='https://github.com/ryangrvr/TestingGRUT/blob/%s/'%full;have=set(git('ls-tree','-r','--name-only',full,D+'/').decode().split('\n'))
get=lambda f:git('show','%s:%s/%s'%(full,D,f))
whole=get('whole.py').decode();todo=['whole']+[p for p in re.findall(r"\('([a-z_]+)(?: [\d. ]+)?',",whole)];seen=set();files=set()
while todo:
    p=todo.pop();f=p+'.py'
    if p in seen or D+'/'+f not in have:continue
    seen.add(p);files.add(f);s=get(f).decode()
    for n in ast.walk(ast.parse(s)):
        for m in([a.name for a in n.names] if isinstance(n,ast.Import) else [n.module or ''] if isinstance(n,ast.ImportFrom) else []):todo.append(m.split('.')[0])
    for d in re.findall(r"['\"/]([\w.]+\.(?:json|c|txt|npz|npy|cpp|dat))['\"]",s):
        if D+'/'+d in have:files.add(d)
os.makedirs(out+'/code',exist_ok=True);man={}
for f in sorted(files):b=get(f);open(out+'/code/'+f,'wb').write(b);man['code/'+f]=hashlib.sha256(b).hexdigest()
pc=git('rev-parse',sys.argv[3] if len(sys.argv)>3 else '18d1df4d').decode().strip();pp='paper_grut_1.0/'
for f in git('ls-tree','-r','--name-only',pc,pp).decode().split():
    r=f[len(pp):]
    if r.startswith('check/') or r in('main.tex','refs.tex','refs.json') or r.startswith('figures/') or r.endswith('_paper.pdf'):
        b=git('show',pc+':'+f);n='PAPER.pdf' if r.endswith('_paper.pdf') else 'paper/'+r;os.makedirs(os.path.dirname(out+'/'+n),exist_ok=True);open(out+'/'+n,'wb').write(b);man[n]=hashlib.sha256(b).hexdigest()
pdf=git('show',full+':books/GRUT_TEXTBOOK.pdf');open(out+'/TEXTBOOK.pdf','wb').write(pdf);man['TEXTBOOK.pdf']=hashlib.sha256(pdf).hexdigest()
def link(m):
    t=m.group(1)
    if t.endswith('GRUT_TEXTBOOK.pdf'):return '](TEXTBOOK.pdf)'
    if t.startswith(('http','#')):return m.group(0)
    p,_,a=t.partition('#');q=os.path.normpath(os.path.join(D,p));return ']('+(web+q if os.path.basename(p) not in files else 'code/'+os.path.basename(p))+('#'+a if a else '')+')'
th=re.sub(r'\]\(([^)\s]+)\)',link,get('GRUT.md').decode());open(out+'/THEORY.md','w').write(th);man['THEORY.md']=hashlib.sha256(th.encode()).hexdigest()
json.dump(dict(source='ryangrvr/TestingGRUT',version='1.0.1',commit=full,paper_commit=pc,files=man),open(out+'/MANIFEST.json','w'),indent=1);print(len(files),'files from',full)
