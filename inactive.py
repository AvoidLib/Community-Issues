import os
import json
import subprocess
from datetime import datetime, timezone

text = subprocess.run("gh api -X GET search/issues -f q='repo:{} is:issue state:open label:triage -updated:>@today-7d'".format(os.environ['GH_REPO']), text=True, shell=True).stdout

issues = json.loads(text.strip())
#now = datetime.now(timezone.utc)

for issue in issues:
  #updatedAt = datetime.fromisoformat(issue['updated_at'])
  #if (now - updatedAt).days >= 3:

  num = issue['number']
  subprocess.run('gh issue edit {} --remove-label "triage"'.format(num), shell=True)
  subprocess.run('gh issue close {} --reason "not planned"'.format(num), shell=True)
