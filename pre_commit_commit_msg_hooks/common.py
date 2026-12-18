import re
import sys

def get_commit_msg_lines():
    filename = sys.argv[1]

    with open(filename, mode='r') as f:
        tmpfile = f.readlines()

    lines = [l.strip() for l in tmpfile]
    summary = lines[0]

    # We don't want to work on git's auto-generated messages
    if summary.startswith('squash!') or summary.startswith('fixup!'):
        return None, None

    # Remove any leading Jira issue before further checks
    # This makes checking for a jira issue impossible, though.
    if r := re.match(r'[A-Z]{4,}-\d+[-_ ]+(.*)', summary):
        summary = r.group(1)

    description = []
    others = []
    if len(lines) > 1:
        # Remove contiguous blocks of # or blank lines at the end
        for line in lines[1:]:
            if not (len(line.strip()) == 0 or line.startswith("#")):
                description.extend(others)
                description.append(line)
                others = []
            else:
                others.append(line)

    return summary, description
