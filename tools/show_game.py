#!/usr/bin/env python3
"""Print matching guide entries and their settings fragments; never touches a device."""
from pathlib import Path
import argparse,json
ROOT=Path(__file__).resolve().parents[1]
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('search',nargs='+',help='Title or game identifier');args=p.parse_args();query=' '.join(args.search).casefold()
 catalogue=json.loads((ROOT/'data/compatibility.json').read_text())['games'];settings={r['id']:r for r in json.loads((ROOT/'data/game-settings.json').read_text())['games']}
 matches=[r for r in catalogue if query in r['title'].casefold() or query in r['id'].casefold()]
 if not matches:p.exit(1,'No matching entry. Try a shorter title or its identifier.\n')
 for r in matches:
  print(f"{r['title']} [{r['id']}]\n  Status: {r['status']}\n  Route: {r['emulator']} ({r['core_key']})\n  CPU: {r['cpu_mode']}\n  Evidence: {r['evidence']}")
  if r['notes']:print('  Note:',r['notes'])
  print('  Settings:',', '.join(settings[r['id']]['settings_files']) or 'No relevant explicit fragment captured; see the game guide.')
if __name__=='__main__':main()
