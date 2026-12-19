#!/usr/bin/env python3
"""GPOS Job003 S9 Hands/PPF — bounded, foreground-only session adapter.

Additive adapter to the unchanged S9 Core client and PPF binding. NEVER starts
on import. No daemon, boot hook, scheduler, shell, APK build, signing or install.
An approved local initializer must supply trusted LocalPins, an S9 private-key
path validated on-device, and the existing Core-signed post() implementation.
A chat payload never supplies paths, executable names, or session settings.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import hashlib
import importlib.util
import time
from typing import Callable

BINDING_SHA = '2a8edb6f2bf693b730c3f41ad9576893c8c1309ffe246a94f7b7fecbf887e2f8'
MAX_DURATION_SECONDS = 1800
MIN_INTERVAL_SECONDS = 15
MAX_INTERVAL_SECONDS = 120
MAX_JOBS = 8
MAX_CONSECUTIVE_ERRORS = 2

class Hold(ValueError):
    pass

@dataclass(frozen=True)
class SessionRules:
    seconds: int = 900
    poll_interval_seconds: int = 30
    max_jobs: int = 4
    max_errors: int = 2

    def check(self):
        if (type(self.seconds) is not int or not 30 <= self.seconds <= MAX_DURATION_SECONDS
                or type(self.poll_interval_seconds) is not int
                or not MIN_INTERVAL_SECONDS <= self.poll_interval_seconds <= MAX_INTERVAL_SECONDS
                or type(self.max_jobs) is not int or not 1 <= self.max_jobs <= MAX_JOBS
                or type(self.max_errors) is not int or not 1 <= self.max_errors <= MAX_CONSECUTIVE_ERRORS):
            raise Hold('HOLD_SESSION_RULES')
        return self

def pinned_module(path: Path):
    if path.is_symlink() or not path.is_file() or path.stat().st_size > 12000:
        raise Hold('HOLD_BINDING_NOT_PLAIN_FILE')
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    if digest != BINDING_SHA:
        raise Hold('HOLD_BINDING_SOURCE_PIN')
    spec = importlib.util.spec_from_file_location('gpos_job003_ppf_pinned_binding', str(path))
    if spec is None or spec.loader is None:
        raise Hold('HOLD_BINDING_IMPORT')
    module = importlib.util.module_from_spec(spec)
    # dataclasses used by the trusted existing binding need a sys.modules entry.
    import sys
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    if module.PROPOSED_ACTION != 'LIL_BAKER_PREFLIGHT' or module.MANIFEST['actions'].keys() != {'inspect'}:
        raise Hold('HOLD_BINDING_ACTION_DRIFT')
    return module

def run_foreground_session(*, binding_path: Path, pins, key: Path, post: Callable,
                           stop: Path, rules: SessionRules = SessionRules(),
                           mono: Callable = time.monotonic,
                           sleep: Callable = time.sleep) -> dict:
    """One bounded session; explicit caller decides when/if it may run.

    `post` should be the exact existing signed S9 client core_post. QA injects
    a fake; the session never generates credentials or performs cloud admin work.
    The STOP sentinel may be created by the local operator and is never removed.
    """
    rules.check()
    if stop.is_symlink():
        raise Hold('HOLD_STOP_SYMLINK')
    # Inspect all source pins and project state before even making the first poll.
    binding = pinned_module(binding_path)
    s9_module = binding.load_s9_client(pins)
    binding.check_project(pins)
    if stop.exists():
        return {'status':'STOPPED','polls':0,'jobs':0,'rejections':0,'errors':0,'poll_attempted':False}
    deadline = mono() + rules.seconds
    polls = jobs = errors = rejects = 0
    result = 'SESSION_LIMIT'
    while mono() < deadline and jobs < rules.max_jobs:
        if stop.exists() or stop.is_symlink():
            result = 'STOPPED';break
        try:
            # The binding's existing core run_once performs a signed poll and
            # a matched success/failure receipt; it never runs remote shell text.
            polls += 1  # count attempted polls, including failures
            status = binding.run_once(pins, key, post=post)
            errors = 0
            if status == 'S9_HANDS_NO_JOB':
                pass
            elif status == 'S9_HANDS_RECEIPT_SENT':
                jobs += 1
            elif status == 'S9_HANDS_REJECTED_OR_HELD':
                jobs += 1
                rejects += 1
                result = 'REJECTED_JOB_STOP';break
            else:
                result = 'HOLD_UNKNOWN_RESULT';break
        except (binding.Hold, s9_module.Hold, OSError, ValueError):
            errors += 1
            # Do not log exception text: it can contain environment or secrets.
            if errors >= rules.max_errors:
                result = 'HOLD_REPEATED_POLL_FAILURE';break
        if mono() >= deadline or jobs >= rules.max_jobs:
            break
        sleep(rules.poll_interval_seconds)
    if result == 'SESSION_LIMIT':
        result = 'MAX_JOBS_REACHED' if jobs >= rules.max_jobs else 'TIME_LIMIT_REACHED'
    return {'status':result, 'polls':polls, 'jobs':jobs,
            'rejections':rejects, 'errors':errors, 'poll_attempted':polls>0}

if __name__ == '__main__':
    print('SOURCE_ONLY: no session auto-start, remote installation or background polling')
