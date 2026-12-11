"""Small local keyword retrieval engine; no network required."""
import json
import re
from pathlib import Path

DOCUMENTS = json.loads(Path(__file__).with_name('knowledge.json').read_text(encoding='utf-8'))
STOP = set('a an the is are my i to how do can you me it for of and in on with what why am have has not no'.split())
ESCALATE = re.compile(r'\b(billing|refund|fraud|stolen|hacked|blocked|sim swap|double charge|charged twice|mobile money|unauthorized|unauthorised|password|otp|pin)\b', re.I)
FOLLOWUP = re.compile(r'\b(still|did not work|didn.t work|unresolved|not fixed|same issue)\b', re.I)

def tokens(value):
    return set(re.findall(r'[a-z0-9]+', value.lower())) - STOP

def retrieve(question):
    query = tokens(question)
    scores = [(len(query & tokens(d['keywords'] + ' ' + d['title'])), d) for d in DOCUMENTS]
    return [d for score, d in sorted(scores, key=lambda x: x[0], reverse=True) if score > 0][:2]

def route(question, previous=''):
    if ESCALATE.search(question) or (previous and FOLLOWUP.search(question)):
        return 'Escalation recommended', [DOCUMENTS[5]]
    docs = retrieve(question)
    if not docs:
        return 'Needs clarification', []
    return 'Knowledge base', docs

def demo_reply(status, docs):
    if status == 'Needs clarification':
        return 'I do not have a matching support article. Please describe your telecom issue or contact verified support.'
    return docs[0]['answer']
