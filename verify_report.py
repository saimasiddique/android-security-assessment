"""Compare a local PDF with the submitted copy without printing its contents."""
import hashlib, json, re, shutil, subprocess, sys
from pathlib import Path

def fingerprint(source):
    digest=hashlib.sha256(source.read_bytes()).hexdigest()
    if not shutil.which('pdftotext'):
        return {'pdf_sha256':digest}
    raw=subprocess.run(['pdftotext','-layout',str(source.resolve()),'-'],
                       check=True,stdout=subprocess.PIPE).stdout.decode('utf-8')
    pages=raw.split('\f')
    result={'pdf_sha256':digest}
    for number in (9,11):
        if len(pages)<number:continue
        block=re.search(r'Java\.perform\(.*?^\s*\}\);\s*$',pages[number-1],re.M|re.S)
        if block:
            compact=''.join(block.group().split())
            result[f'page_{number}_script_sha256']=hashlib.sha256(compact.encode()).hexdigest()
    return result

if __name__=='__main__':
    if len(sys.argv)!=2:sys.exit('Usage: python verify_report.py path-to-private-report.pdf')
    reference=json.loads(Path(__file__).with_name('report-fingerprints.json').read_text())
    observed=fingerprint(Path(sys.argv[1]))
    for key,value in reference.items():
        print(key, 'unavailable' if key not in observed else
              ('match' if observed[key]==value else 'different'))
    sys.exit(0 if observed['pdf_sha256']==reference['pdf_sha256'] else 1)
