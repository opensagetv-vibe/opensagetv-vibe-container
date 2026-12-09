"""Register .225 as a distinct commissioned Android server; never retarget aliases.

Reads ignored private configuration, appends one server only, and prints no
credentials. Existing device/server selections and other settings stay intact.
"""
import argparse,copy,json,tomllib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
path=ROOT.parent/'opensagetv-vibe-android-client/config/firetv.toml'
text=path.read_text(encoding='utf-8')
data=tomllib.loads(text)
host=json.loads((ROOT/'config/ubuntu225.local.json').read_text())
assert host['host']=='192.168.10.225'
parser=argparse.ArgumentParser();parser.add_argument('--native-amd',action='store_true');args=parser.parse_args()
alias='ubuntu_amd' if args.native_amd else 'ubuntu_gpu'
if alias in data.get('servers',{}):
    assert data['servers'][alias]['address']==host['host']
    if args.native_amd:assert data['servers'][alias].get('qualification_profile')=='amd-linux225'
    print('Existing exact '+alias+' alias preserved; no changes')
else:
    value=copy.deepcopy(data['servers']['vibe'])
    value.update(address=host['host'],alias='stock-ubuntu-nvidia',label='Stock Ubuntu RTX 2060',stock=True,
      vibe_sage_jar=False,web_base_url='http://192.168.10.225:8080',
      web_remote_url='http://192.168.10.225:8080/SageTVWebPlayer/miniclient.html',
      web_username=host['web_username'],web_password=host['web_password'],
      core_mcp_base_url='http://192.168.10.225:8270',core_mcp_token=host['core_mcp_token'],
      unraid_host=host['host'],unraid_ssh_username=host['username'],unraid_ssh_password=host['password'],
      unraid_container_name='sagetvopen-sagetv-server-java11-gpu',unraid_appdata_path='/srv/sagetv225/appdata')
    if args.native_amd:value.update(alias='stock-ubuntu-amd',label='Stock Ubuntu RX5500 native Linux',server_platform='linux-native',qualification_profile='amd-linux225')
    def literal(v):
        if isinstance(v,bool):return str(v).lower()
        if isinstance(v,(int,float)):return str(v)
        if isinstance(v,str):return json.dumps(v,ensure_ascii=True)
        if isinstance(v,list) and all(not isinstance(x,dict) for x in v):return '['+', '.join(map(literal,v))+']'
        raise ValueError('Unsupported configuration value')
    addition='\n# '+('STOCK-013' if args.native_amd else 'STOCK-008')+': separately commissioned stock GPU host; existing aliases unchanged.\n[servers.'+alias+']\n'
    for key,v in value.items():
        if key!='smb_mappings':addition+=key+' = '+literal(v)+'\n'
    for mapping in value.get('smb_mappings',[]):
        addition+='\n[[servers.'+alias+'.smb_mappings]]\n'
        addition+=''.join(k+' = '+literal(v)+'\n' for k,v in mapping.items())
    candidate=text+addition
    check=tomllib.loads(candidate)
    assert check['servers']['vibe']==data['servers']['vibe'] and check['devices']==data['devices']
    assert check['servers'][alias]['address']=='192.168.10.225'
    assert all(check['servers'][k]==v for k,v in data['servers'].items())
    if path.read_text(encoding='utf-8')!=text:raise RuntimeError('Config changed; refuse overwrite')
    temporary=path.with_name('firetv.'+('stock013' if args.native_amd else 'stock008')+'.tmp')
    if temporary.exists():raise RuntimeError('Existing staging config; inspect first')
    temporary.write_text(candidate,encoding='utf-8');temporary.replace(path)
    print('Registered '+alias+' at .225; original aliases/devices/settings preserved; no secrets printed')
