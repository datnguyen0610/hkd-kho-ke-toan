import json, sys, urllib.request, re
DOC = sys.argv[1]; src = sys.argv[2]
def call(method, path, body=None):
    req = urllib.request.Request("https://ndg-sync.ndg-ai.workers.dev/lark/api",
        data=json.dumps({"method":method,"path":path,"body":body}).encode(),
        headers={"content-type":"application/json","user-agent":"curl/8.5.0"})
    return json.loads(urllib.request.urlopen(req).read())
def runs(t):
    out=[]
    for i,p in enumerate(re.split(r'(\*\*[^*]+\*\*)', t)):
        if not p: continue
        if p.startswith('**'): out.append({"text_run":{"content":p[2:-2],"text_element_style":{"bold":True}}})
        else: out.append({"text_run":{"content":p}})
    return out
blocks=[]
for line in open(src, encoding='utf-8').read().splitlines()[1:]:
    if not line.strip(): continue
    if line.startswith('## '): blocks.append({"block_type":4,"heading2":{"elements":runs(line[3:])}})
    elif line.startswith('- '): blocks.append({"block_type":12,"bullet":{"elements":runs(line[2:])}})
    elif re.match(r'^\d+\. ', line): blocks.append({"block_type":13,"ordered":{"elements":runs(re.sub(r'^\d+\. ','',line))}})
    else: blocks.append({"block_type":2,"text":{"elements":runs(line)}})
for i in range(0,len(blocks),40):
    r=call("POST",f"/open-apis/docx/v1/documents/{DOC}/blocks/{DOC}/children",{"children":blocks[i:i+40],"index":-1})
    print(r.get("code"), r.get("msg"))
