# hook

hush works only if someone remembers to run it. hook runs hush on the paths you pass and exits 1 when hush redacts a secret.

```
python hook.py check secret.txt
```

hush is `HUSH_PY`, or `../hush/hush.py` if that file exists.

```
hush: 1 redacted (assignment)
token=[redacted]
hook: refused, hush redacted a secret
```

Exit code is hush's exit code. `python hook.py install` writes `.git/hooks/pre-commit` in the current repo. That hook is a file on disk. It does not talk to GitHub.

```
python -m unittest test_hook.py
```

Standard library only. The check needs the hush script from [hush](https://github.com/Osman-Kuzu/hush).

What is not built yet is in [ROADMAP.md](ROADMAP.md): a file list taken from `git diff --cached` instead of the arguments.
