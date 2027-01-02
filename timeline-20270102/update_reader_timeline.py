"""Replace only the timeline field of the server reader snapshot (2027-01-02, 92 events)."""
import json
import os
import pwd
import shutil
import sys

reader_path = sys.argv[1] if len(sys.argv) > 1 else '/opt/silievo/contracts/examples/reader.json'
timeline_path = sys.argv[2] if len(sys.argv) > 2 else '/tmp/timeline-20270102/timeline-92.json'
backup_path = reader_path + '.bak-20270102-92'
with open(timeline_path, encoding='utf-8') as handle:
    timeline = json.load(handle)
assert isinstance(timeline, list) and len(timeline) == 92, len(timeline)
assert timeline[0].get('id') == 'raise-act-2027', timeline[0].get('id')
with open(reader_path, encoding='utf-8') as handle:
    reader = json.load(handle)
assert len(reader.get('stories', [])) > 0
if not os.path.exists(backup_path):
    shutil.copy2(reader_path, backup_path)
    print('backup', backup_path)
reader['timeline'] = timeline
tmp_path = reader_path + '.tmp92'
with open(tmp_path, 'w', encoding='utf-8') as handle:
    json.dump(reader, handle, ensure_ascii=False, separators=(',', ':'))
os.chmod(tmp_path, 0o644)
pw = pwd.getpwnam('silievo')
os.chown(tmp_path, pw.pw_uid, pw.pw_gid)
os.replace(tmp_path, reader_path)
print('reader timeline updated to', len(reader['timeline']), 'stories', len(reader['stories']))
