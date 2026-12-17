#!/usr/bin/env python3
"""Validate this text-only guide locally; no network or device operations."""
from pathlib import Path
import json,re,csv,sys
from urllib.parse import unquote
ROOT=Path(__file__).resolve().parents[1]
def main():
 errors=[];files=[p for p in ROOT.rglob('*') if p.is_file() and '.git' not in p.parts and '__pycache__' not in p.parts]
 allowed={'.md','.json','.csv','.cfg','.opt','.rmp','.ini','.py','.yml','.yaml'}
 for p in files:
  rel=p.relative_to(ROOT).as_posix()
  if p.is_symlink():errors.append('Symlink: '+rel)
  if p.suffix not in allowed and p.name not in ['LICENSE','.gitignore']:errors.append('Unexpected file type: '+rel)
  try:text=p.read_text(encoding='utf-8')
  except UnicodeError:errors.append('Binary/non-UTF8 file: '+rel);continue
  for pattern,label in [(r'/(?:Users|home)/[^\s/]+','private home path'),(r'archive\.org/(?:download|details)','game-source location'),(r'adb\s+-s\s+[A-Za-z0-9]{8,}','hardcoded device serial'),(r'BEGIN (?:RSA |OPENSSH )?PRIVATE KEY','private key'),(r'plugin[:][/][/]' ,'session-only link')]:
   if re.search(pattern,text):errors.append(label+': '+rel)
  if p.suffix in ['.cfg','.opt','.rmp','.ini','.json','.csv']:
   for pattern in [r'https?://[^\s"<>]+\.(?:png|jpe?g|webp)',r'/(?:RaOverlay|overlays|image|images)/',r'favoriteStatus',r'recentStatus']:
    if re.search(pattern,text):errors.append('Private/media field in data/settings: '+rel)
  if p.suffix=='.json':
   try:json.loads(text)
   except ValueError as e:errors.append('Invalid JSON '+rel+': '+str(e))
  if p.suffix=='.md':
   for link in re.findall(r'\]\(([^)]+)\)',text):
    link=link.strip('<>')
    if '://' in link or link.startswith(('#','mailto:')):continue
    local=unquote(link.split('#',1)[0]);target=(p.parent/local).resolve()
    if not target.is_relative_to(ROOT) or not target.exists():errors.append('Broken/escaping link '+rel+': '+link)
 data=json.loads((ROOT/'data/compatibility.json').read_text())['games'];settings=json.loads((ROOT/'data/game-settings.json').read_text())['games'];ids=[r['id'] for r in data]
 if len(ids)!=len(set(ids)):errors.append('Duplicate game IDs')
 if sum(r['added_to_reference_tate'] for r in data)!=441:errors.append('Expected441 additions')
 if sum(r['review_category']=='SLOW' for r in data)!=42:errors.append('Expected42 SLOW entries')
 if sum(r['status']=='unresolved' for r in data)!=45:errors.append('Expected42 SLOW plus3 additional cautions')
 if any(r['review_category']=='OMIT' for r in data):errors.append('Retired OMIT category')
 if set(ids)!={r['id'] for r in settings}:errors.append('Settings IDs differ from catalogue')
 for r in settings:
  for f in r['settings_files']:
   if not (ROOT/f).is_file():errors.append('Missing settings file: '+f)
 with (ROOT/'data/compatibility.csv').open(newline='') as f:
  csvrows=list(csv.DictReader(f))
  if {r['id'] for r in csvrows}!=set(ids):errors.append('CSV IDs differ from JSON')
 print(f'Checked {len(files)} text files; {len(ids)} catalogue entries;441 historical additions;42 SLOW entries;3 additional cautions.')
 if errors:
  print('\n'.join(errors));return 1
 print('PASS: file types, JSON/CSV, catalogue coverage, local links, settings references and private/media checks.');return 0
if __name__=='__main__':sys.exit(main())
