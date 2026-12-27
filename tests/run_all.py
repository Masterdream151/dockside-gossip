import glob,os,subprocess,sys
here=os.path.dirname(os.path.abspath(__file__)); bad=0
for f in sorted(glob.glob(here+'/test_*.py')):
    r=subprocess.run([sys.executable,f],capture_output=True,text=True); out=r.stdout.splitlines()
    fails=[l for l in out if l.startswith('FAIL') or (l.startswith('errors') and l!='errors []')]+(r.stderr.splitlines()[-1:] if r.returncode else []); bad+=len(fails)
    print(f"{os.path.basename(f):36} {sum(l.startswith('ok') for l in out)} ok, {len(fails)} failed",*fails,sep='\n   ' if fails else '')
sys.exit(bool(bad))
