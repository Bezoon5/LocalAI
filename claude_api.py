"""Optional manually selected Claude Opus 5.5 text API."""
import json,os,urllib.request

def stream(messages,system=''):
    key=os.getenv('ANTHROPIC_API_KEY','').strip()
    if not key:raise ValueError('ANTHROPIC_API_KEY is not set')
    payload={'model':'claude-opus-5-5','max_tokens':4096,'messages':messages,'stream':True}
    if system:payload['system']=system
    req=urllib.request.Request('https://api.anthropic.com/v1/messages',json.dumps(payload).encode(),{'x-api-key':key,'anthropic-version':'2023-06-01','content-type':'application/json'})
    with urllib.request.urlopen(req,timeout=900) as r:
        for line in r:
            line=line.decode().strip()
            if line.startswith('data: '):
                try:event=json.loads(line[6:])
                except json.JSONDecodeError:continue
                if event.get('type')=='error':raise RuntimeError(str(event.get('error')))
                if event.get('type')=='content_block_delta':
                    delta=event.get('delta',{})
                    if delta.get('type')=='text_delta':yield delta.get('text','')
