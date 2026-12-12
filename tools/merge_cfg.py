#!/usr/bin/env python3
"""Merge a flat RetroArch fragment into a NEW local output file. No device access."""
from pathlib import Path
import argparse,re
KEY=re.compile(r'^\s*([\w.:-]+)\s*=')
def entries(text):
 result={}
 for line in text.splitlines():
  if line.strip().startswith('['):raise ValueError('Sectioned INI files are not supported; merge Flycast sections manually.')
  m=KEY.match(line)
  if m:
   if m[1] in result:raise ValueError('Duplicate key: '+m[1])
   result[m[1]]=line
  elif line.strip() and not line.lstrip().startswith(('#',';')):raise ValueError('Unrecognized config line: '+line[:80])
 return result

def merge(original,fragment):
 old=entries(original);updates=entries(fragment);seen=set();lines=[]
 for line in original.splitlines():
  m=KEY.match(line)
  if m and m[1] in updates:lines.append(updates[m[1]]);seen.add(m[1])
  else:lines.append(line)
 for key,line in updates.items():
  if key not in seen:lines.append(line)
 return '\n'.join(lines)+'\n'

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('original',type=Path);p.add_argument('fragment',type=Path);p.add_argument('--output',required=True,type=Path);a=p.parse_args()
 if a.output.exists() or a.output.resolve() in [a.original.resolve(),a.fragment.resolve()]:p.error('Output must be a new file; originals are never overwritten.')
 try:result=merge(a.original.read_text(),a.fragment.read_text())
 except (OSError,ValueError) as e:p.error(str(e))
 with a.output.open('x') as f:f.write(result)
 print('Wrote',a.output,'— compare it with your original before copying it anywhere.')
if __name__=='__main__':main()
