import os
import sys
import string
import subprocess

def flag():
  subprocess.run("gh issue delete {} --yes".format(os.environ['ISSUE_NUM']), shell=True)
  subprocess.run('gh api --method PUT -H "Accept: application/vnd.github+json" -H "X-GitHub-Api-Version: 2026-03-10" /orgs/AvoidLib/blocks/{}'.format(os.environ['ISSUE_USER']), shell=True)

  sys.exit(0)

def analyze():
  if os.environ['ISSUE_USER'].strip() == 'Olafcio1':
    if not os.environ['ISSUE_TITLE'].strip().startswith('test:'):
      return

  body = os.environ['ISSUE_BODY']
  sections = ["\n".join(sct.split("\n")[1:]).strip() for sct in body.split("###")]

  if sections[0] == "":
    sections.pop(0)
  
  if len(sections) <= 2:
    flag()

  if len(sections[0].split(" ")) < 6 and (len(sections) < 3 or len(sections[3].split(" ")) <= 6):
    flag()
  
  checksame(sections)
  checkwords(sections)
  checkcapt(sections)

  num = os.environ['ISSUE_NUM']
  if sections[1] == "Avoid":
    subprocess.run('gh issue edit {} --add-label "project: Avoid Framework"'.format(num), shell=True)
  elif sections[1] == "Backported":
    subprocess.run('gh issue edit {} --add-label "project: Backported"'.format(num), shell=True)
  elif sections[1] == "Avoid Mod Template":
    subprocess.run('gh issue edit {} --add-label "project: Mod Template"'.format(num), shell=True)

def hasletters(word):
  for letter in word:
    if letter in string.ascii_letters:
      return True

  return False

def checkcapt(sections):
  for sct in sections:
    if hasletters(sct) and sct.upper()==sct:
      flag()

def checksame(sections):
  initial = sections[0].lower()

  for sct in sections[1:]:
    if sct.lower() != initial:
      return

  flag()

def norept(word):
  out = ""
  last = ""

  for letter in word:
    if letter != last:
      out += letter
      last = letter

  return out

def checkwordsin(sct):
  bad = ("claude", "chatgpt", "artificialintelligence", "—", "–", "ai-powered",)
  sct = norept(sct.replace(" ", "").lower())

  for word in bad:
    if norept(word) in sct:
      flag()

def checkwords(sections):
  for sct in sections:
    if checkwordsin(sct):
      flag()

analyze()
