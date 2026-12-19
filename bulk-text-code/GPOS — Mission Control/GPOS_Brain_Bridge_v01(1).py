"""GPOS Brain Bridge v0.1: local-only, text-only inference candidate.
Does not touch TOOL006, protected sources, devices, secrets, files or arbitrary tools.
Requires an already-running llama.cpp OpenAI-compatible server on 127.0.0.1:9931.
"""
import argparse
import json
import sys
import time
import urllib.error
import urllib.request
import uuid

BASE = 'http://127.0.0.1:9931'
PROMPTS = {
    'Jenny': ('You are Jenny, the GPOS technical specialist. Analyze the engineering task. '
              'Be concrete, identify assumptions and next actions. Do not claim you executed tools.'),
    'Mayya': ('You are Mayya, the GPOS QA specialist. Review Jenny\'s answer critically. '
              'Find unsupported claims, incorrect technical assumptions and the smallest useful test. '
              'Do not claim you executed tests.'),
}


def request_json(path, data=None, timeout=180):
    if not path.startswith('/') or '://' in path:
        raise ValueError('Only local server API paths are permitted')
    payload = None if data is None else json.dumps(data).encode('utf-8')
    headers = {'Accept': 'application/json'}
    if payload is not None:
        headers['Content-Type'] = 'application/json'
    req = urllib.request.Request(BASE + path, data=payload, headers=headers,
                                 method='POST' if payload is not None else 'GET')
    with urllib.request.urlopen(req, timeout=timeout) as response:
        return json.loads(response.read(2_000_001).decode('utf-8'))


def select_model():
    result = request_json('/v1/models', timeout=8)
    names = result.get('data', [])
    if not names or not names[0].get('id'):
        raise ValueError('No loaded model was reported')
    return names[0]['id']


def ask(model, role, prompt):
    result = request_json('/v1/chat/completions', {
        'model': model,
        'messages': [{'role': 'system', 'content': PROMPTS[role]},
                     {'role': 'user', 'content': prompt}],
        'temperature': 0.2,
        'max_tokens': 450,
        'stream': False,
    })
    choices = result.get('choices', [])
    if not choices:
        raise ValueError(role + ': no completions returned')
    content = choices[0].get('message', {}).get('content')
    if not isinstance(content, str) or not content.strip():
        raise ValueError(role + ': no answer text (model may have emitted reasoning only)')
    return content.strip()


def main():
    p = argparse.ArgumentParser(description='Isolated local GPOS Brain proof; no device or build commands')
    p.add_argument('--check', action='store_true', help='Check whether a real local model is available')
    p.add_argument('--job', type=str, help='Question for Jenny and Mayya')
    args = p.parse_args()
    if not args.check and not args.job:
        p.error('Provide --check or --job "a question"')
    start = time.monotonic()
    try:
        model = select_model()
        if args.check:
            print(json.dumps({'status': 'MODEL_ENDPOINT_AVAILABLE', 'backend': BASE,
                              'model': model, 'inference_tested': False}, indent=2))
            return 0
        if len(args.job) > 4000:
            raise ValueError('Work request exceeds 4000 characters')
        jenny = ask(model, 'Jenny', args.job)
        review = ('Original engineering task:\n' + args.job + '\n\n'
                  'Jenny\'s proposed answer:\n' + jenny + '\n\n'
                  'Please challenge it and identify what evidence is missing.')
        mayya = ask(model, 'Mayya', review)
        print(json.dumps({
            'job_id': uuid.uuid4().hex,
            'status': 'TWO_MODEL_CALLS_RECEIVED',
            'proof_class': 'LOCAL_INFERENCE_NOT_INDEPENDENT_AGENTS',
            'backend': BASE, 'model': model,
            'jenny': jenny, 'mayya': mayya,
            'elapsed_seconds': round(time.monotonic() - start, 2),
            'tool006_connected': False, 'ant_farm_connected': False,
            'device_tested': False, 'owner_release': False,
        }, ensure_ascii=False, indent=2))
        return 0
    except (urllib.error.URLError, TimeoutError, ValueError, json.JSONDecodeError) as ex:
        print(json.dumps({'status': 'HOLD_MODEL_NOT_QUALIFIED', 'reason': str(ex),
                          'backend': BASE, 'tool006_connected': False}), file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
