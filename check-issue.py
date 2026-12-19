import os
import sys
import string
import subprocess

def flag():
  num = os.environ['ISSUE_NUM']

  subprocess.run('gh issue edit {} --add-label "invalid" --remove-label "triage"'.format(num), shell=True)
  subprocess.run('gh issue close {} --reason "not planned"'.format(num), shell=True)
  subprocess.run('gh issue comment {} --body "Your issue title seems to be very short.<br/>Please enrich it with more words and reopen the issue."'.format(num), shell=True)

  sys.exit(0)

def analyze():
  if os.environ['ISSUE_USER'].strip() == 'Olafcio1':
    if os.environ['ISSUE_TITLE'].strip().startswith('bypass:'):
      return

  title = os.environ['ISSUE_TITLE']
  if len(title.split(" ")) < 3 or len(title) < 11:
    flag()

  num = os.environ['ISSUE_NUM']
  subprocess.run('gh issue edit {} --remove-label "invalid" --add-label "triage"'.format(num), shell=True)

analyze()
