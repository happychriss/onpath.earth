#!/usr/bin/env python3
"""Exercise launch guards and release-to-review cleanup in a disposable copy."""
from pathlib import Path
import json, os, shutil, subprocess, sys, tempfile

ROOT=Path(__file__).resolve().parents[1]

with tempfile.TemporaryDirectory(prefix='onpath-release-check-') as folder:
    work=Path(folder)
    for source in [*ROOT.glob('*.py'),*ROOT.glob('home_*.html'),ROOT/'site-config.json']:
        shutil.copy2(source,work/source.name)
    (work/'assets').symlink_to(ROOT/'assets',target_is_directory=True)
    (work/'scripts').mkdir()
    shutil.copy2(ROOT/'scripts/check_site.py',work/'scripts/check_site.py')
    config=json.loads((work/'site-config.json').read_text())

    def settings(legal,indexing):
        config.update(legal_review_complete=legal,search_indexing_enabled=indexing)
        (work/'site-config.json').write_text(json.dumps(config))

    def build(*args,blocked=False,expected='review',branch=None):
        env=dict(os.environ)
        env.pop('CF_PAGES_BRANCH',None)
        if branch is not None:env['CF_PAGES_BRANCH']=branch
        result=subprocess.run([sys.executable,'build.py',*args],cwd=work,env=env,capture_output=True,text=True)
        if blocked:
            if result.returncode==0 or 'Release blocked:' not in result.stderr:
                raise SystemExit('Launch guard failed: '+result.stdout+result.stderr)
        else:
            if result.returncode:raise SystemExit(result.stdout+result.stderr)
            if 'mode: '+expected not in result.stdout:raise SystemExit('Unexpected build mode: '+result.stdout)
            subprocess.run([sys.executable,'scripts/check_site.py'],cwd=work,check=True,capture_output=True)

    settings(False,False)
    build()  # Current production settings remain a review build.
    build('--release',blocked=True)
    settings(False,True)
    build(blocked=True)  # The indexing switch cannot bypass legal review.
    settings(True,False)
    build()  # Legal completion alone never publishes the site.
    settings(True,True)
    build(expected='release',branch='main')  # Existing hosting command works on main.
    build('--release',branch='preview/test')  # Preview branches cannot expose indexable output.
    build(expected='release')
    build('--review')  # Removes the release sitemap and restores every noindex rule.
    settings(True,False)
    build('--release',expected='release')  # Explicit release validation remains supported.
    legal=work/'legal_content.py'
    legal.write_text(legal.read_text()+"\nDE_PRIVACY.append(('Review', '<p>[[OWNER: confirm deployment]]</p>'))\n")
    build('--release',blocked=True)  # A completed checkbox cannot hide unresolved legal text.

print('PASS: launch guards, release metadata/sitemap and release-to-review cleanup')
