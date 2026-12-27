import os
HERE=os.path.dirname(os.path.abspath(__file__))+'/'
os.chdir(HERE); os.makedirs('shots',exist_ok=True)
URL='file://'+os.path.abspath(HERE+'../index.html')
exe=os.environ.get('CHROME') or next((p for p in('/usr/bin/google-chrome','/usr/bin/chromium') if os.path.exists(p)),None)
CHROME={'executable_path':exe} if exe else {}          # otherwise Playwright's own Chromium
B=HERE+'../node_modules/@fontsource/'
css=''
import base64
for f,n,ws in [('grandstander','Grandstander',[600,800]),('nunito','Nunito',[600,800])]:
    for w in ws:
        d=base64.b64encode(open(f'{B}{f}/files/{f}-latin-{w}-normal.woff2','rb').read()).decode()
        css+=f"@font-face{{font-family:{n};font-weight:{w};src:url(data:font/woff2;base64,{d})}}"
def route(c): c.route('**/fonts.googleapis.com/**',lambda r:r.fulfill(body=css,content_type='text/css'))
