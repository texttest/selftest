#!/usr/bin/env python

# Stand-in for an application under test driven by a hand-written use case script,
# which would normally call step definitions using Selenium, Playwright, pywinauto etc.

import os
import runpy

def describe(path):
    sandbox = os.getenv("TEXTTEST_SANDBOX")
    if path.startswith(sandbox):
        return "<sandbox>" + path[len(sandbox):].replace(os.sep, "/")
    return path

replayScript = os.getenv("USECASE_REPLAY_SCRIPT")
if replayScript:
    print("Replaying", describe(replayScript))
else:
    print("No replay script")

recordScript = os.getenv("USECASE_RECORD_SCRIPT")
if recordScript:
    print("Recording to", describe(recordScript))

# TextTest always sets this for its own purposes, we only care if it's been set up for StoryText in the test
storytextHome = os.getenv("STORYTEXT_HOME", "")
if storytextHome.endswith("_files"):
    print("StoryText files in", os.path.basename(storytextHome))

if replayScript and replayScript.endswith(".py"):
    runpy.run_path(replayScript, run_name="__main__")
