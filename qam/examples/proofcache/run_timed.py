"""Einen Build-Befehl mit Zeitstempeln je Ausgabezeile laufen lassen und nach einer Frist anhalten.

    python -m qam.examples.proofcache.run_timed --stop-after 4500 --log run.log -- ./bootstrap.sh
    python -m qam.examples.proofcache.run_timed --stop-on '^names: os$' --log run.log -- ./bootstrap.sh

Jede Zeile der Ausgabe bekommt die Sekunden seit dem Start. Nach der Frist oder bei der ersten Zeile, auf die
``--stop-on`` passt (Haltepunkt), bekommt die ganze Prozessgruppe SIGTERM (nach 20 s SIGKILL). Am Ende steht eine JSON-Zeile mit Dauer, Rueckgabewert
und ob angehalten wurde.
"""

import argparse
import json
import re
import os
import signal
import subprocess
import sys
import threading
import time


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--stop-after', type=float, default=0, help='Sekunden; 0 = nie anhalten')
    ap.add_argument('--stop-on', default=None, help='regulaerer Ausdruck: bei der ersten passenden Zeile anhalten')
    ap.add_argument('--log', required=True)
    ap.add_argument('--cwd', default='.')
    ap.add_argument('cmd', nargs=argparse.REMAINDER)
    a = ap.parse_args()
    cmd = a.cmd[1:] if a.cmd and a.cmd[0] == '--' else a.cmd
    t0 = time.time()
    p = subprocess.Popen(cmd, cwd=a.cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                         start_new_session=True, bufsize=1, text=True, errors='replace')
    stopped = {'v': False}

    def stop():
        if p.poll() is None and not stopped['v']:
            stopped['v'] = True
            os.killpg(p.pid, signal.SIGTERM)
            for _ in range(20):
                if p.poll() is not None:
                    return
                time.sleep(1)
            os.killpg(p.pid, signal.SIGKILL)

    def stopper():
        if a.stop_after <= 0:
            return
        end = t0 + a.stop_after
        while p.poll() is None and time.time() < end:
            time.sleep(1)
        if p.poll() is None:
            stopped['v'] = True
            os.killpg(p.pid, signal.SIGTERM)
            for _ in range(20):
                if p.poll() is not None:
                    return
                time.sleep(1)
            os.killpg(p.pid, signal.SIGKILL)

    threading.Thread(target=stopper, daemon=True).start()
    with open(a.log, 'a', encoding='utf-8') as log:
        pattern = re.compile(a.stop_on) if a.stop_on else None
        for line in p.stdout:
            log.write(f'{time.time() - t0:9.1f} {line}')
            log.flush()
            if pattern and pattern.search(line.rstrip('\n')):
                threading.Thread(target=stop, daemon=True).start()
                pattern = None
        rc = p.wait()
        summary = {'seconds': round(time.time() - t0, 1), 'rc': rc, 'stopped': stopped['v'], 'cmd': cmd,
                   'stop_on': a.stop_on}
        log.write('#SUMMARY ' + json.dumps(summary) + '\n')
    print(json.dumps(summary))


if __name__ == '__main__':
    main()
