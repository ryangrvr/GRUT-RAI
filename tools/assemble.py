"""Builds the release from one frozen commit of TestingGRUT, and nothing else.   python tools/assemble.py <TestingGRUT checkout> <commit> <commit of the second hand's programs>
Takes the page GRUT.md as THEORY.md (links to other pages become fixed links to that commit), the book with its source and pictures, every program that the book or the checker whole.py names, with its data, and the programs of the second hand as check/. Writes MANIFEST.json."""
import sys,os,re,ast,json,hashlib,subprocess
repo=sys.argv[1];commit=sys.argv[2];out=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));D='research/reality_framework/zero_and_one_20261230'
git=lambda *a:subprocess.run(['git','-C',repo,*a],capture_output=True,check=True).stdout
full=git('rev-parse',commit).decode().strip();web='https://github.com/ryangrvr/TestingGRUT/blob/%s/'%full;have=set(git('ls-tree','-r','--name-only',full,D+'/').decode().split('\n'))
get=lambda f:git('show','%s:%s/%s'%(full,D,f))
whole=get('whole.py').decode();book=git('show',full+':books/GRUT_V1.md').decode();todo=['whole','shake_grid']+[p for p in re.findall(r"\('([a-z_0-9]+)(?: [\w. ]+)?',",whole)]+re.findall(r'`([a-z_0-9]+)\.py[^`]*`',book);seen=set();files=set()
while todo:
    p=todo.pop();f=p+'.py'
    if p in seen or D+'/'+f not in have:continue
    seen.add(p);files.add(f);s=get(f).decode()
    for n in ast.walk(ast.parse(s)):
        for m in([a.name for a in n.names] if isinstance(n,ast.Import) else [n.module or ''] if isinstance(n,ast.ImportFrom) else []):todo.append(m.split('.')[0])
    for d in re.findall(r"['\"/]([\w.]+\.(?:json|c|txt|npz|npy|cpp|dat))['\"]",s):
        if D+'/'+d in have:files.add(d)
files|={os.path.basename(f) for f in have if re.fullmatch(r'(sky_(\d\.\d+|burst)|bend_(\d\.\d+_)?[+-][\d.]+|weaken_3\.\d+|map_v1|reality_v1)\.json|(shake_gauge|sentences|clumps_runs|burst_length|v1_numbers|sky_3\.106|one_theory|one_theory_check|one_theory_products|mixing_check)\.txt|shake_gauge\.c',os.path.basename(f))}
os.makedirs(out+'/code',exist_ok=True);man={}
def put(n,b):os.makedirs(os.path.dirname(out+'/'+n) or out,exist_ok=True);open(out+'/'+n,'wb').write(b);man[n]=hashlib.sha256(b).hexdigest()
for f in sorted(files):b=get(f);open(out+'/code/'+f,'wb').write(b);man['code/'+f]=hashlib.sha256(b).hexdigest()
pc=git('rev-parse',sys.argv[3]).decode().strip();pp='paper_grut_1.0/check/'
for f in git('ls-tree','-r','--name-only',pc,pp).decode().split():put('check/'+f[len(pp):],git('show',pc+':'+f))
for f in('joined.py','joined.txt','second_reading.py','second_reading.txt','from_the_looks.py','from_the_looks.txt'):put('check/'+f,git('show',pc+':research/synthesis_20270101/'+f))
for f in('stays.py','stays.txt','shake_again.txt'):
    if git('ls-tree','-r','--name-only',pc,'research/direction_20270101/'+f):put('check/'+f,git('show',pc+':research/direction_20270101/'+f))
put('BOOK.pdf',git('show',full+':books/GRUT_V1.pdf'))
for f in ['GRUT_V1.md','GRUT_V1.css','print.css','build_pdf.sh']+[x[6:] for x in git('ls-tree','-r','--name-only',full,'books/textbook_figures/').decode().split()]:put('book/'+f,git('show',full+':books/'+f))
def link(m):
    t=m.group(1)
    if t.endswith('GRUT_V1.pdf'):return '](BOOK.pdf)'
    if t.endswith('GRUT_V1.md'):return '](book/GRUT_V1.md)'
    if t.startswith(('http','#')):return m.group(0)
    p,_,a=t.partition('#');q=os.path.normpath(os.path.join(D,p));return ']('+(web+q if os.path.basename(p) not in files else 'code/'+os.path.basename(p))+('#'+a if a else '')+')'
th=re.sub(r'\]\(([^)\s]+)\)',link,get('GRUT.md').decode());open(out+'/THEORY.md','w').write(th);man['THEORY.md']=hashlib.sha256(th.encode()).hexdigest()
json.dump(dict(source='ryangrvr/TestingGRUT',version='1',commit=full,check_commit=pc,files=man),open(out+'/MANIFEST.json','w'),indent=1);print(len(files),'files from',full)
