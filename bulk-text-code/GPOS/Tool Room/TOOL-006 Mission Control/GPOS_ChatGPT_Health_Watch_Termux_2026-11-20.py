# GPOS ChatGPT Health Watch — foreground, read-only, no files
import datetime, json, time
import urllib.request, urllib.error

SITE = 'https://chatgpt.com/'
STATUS = 'https://status.openai.com/api/v2/summary.json'
INTERVAL = 60

def site_probe():
    try:
        req = urllib.request.Request(SITE, headers={'User-Agent': 'GPOS-Health-Watch/0.1'})
        with urllib.request.urlopen(req, timeout=8) as response:
            return 'SITE_HTTP_' + str(response.status)
    except urllib.error.HTTPError as error:
        return 'SITE_REACHABLE_HTTP_' + str(error.code)
    except Exception as error:
        return 'SITE_CONNECTION_FAIL_' + type(error).__name__

def status_probe():
    try:
        with urllib.request.urlopen(STATUS, timeout=8) as response:
            report = json.loads(response.read(200000))
        summary = report.get('status', {})
        indicator = summary.get('indicator', 'unknown')
        components = report.get('components', [])
        convo = next((c.get('status', 'unknown') for c in components
                      if c.get('name') == 'Conversations'), 'not_listed')
        return 'STATUS_' + str(indicator).upper() + '/CONVERSATIONS_' + str(convo).upper()
    except Exception as error:
        return 'STATUS_CHECK_FAIL_' + type(error).__name__

print('GPOS HEALTH WATCH | read-only | every 60 sec | Ctrl+C stops', flush=True)
print('CALL_TOOL=UNKNOWN (private ChatGPT operation; cannot be tested here)', flush=True)
try:
    while True:
        clock = datetime.datetime.now().astimezone().strftime('%Y-%m-%d %H:%M:%S %z')
        print(clock, '|', site_probe(), '|', status_probe(), flush=True)
        time.sleep(INTERVAL)
except KeyboardInterrupt:
    print('GPOS HEALTH WATCH STOPPED', flush=True)
