#!/bin/sh
# Navigator's launcher, as installed by the .deb and .rpm.
#
# The application and its dependencies live in a private directory rather than
# in the system site-packages, so a system package neither collides with a pip
# install nor is broken by one.  Everything in that directory is pure Python,
# which is what lets one architecture-independent package serve every
# interpreter from 3.12 onwards -- a venv could not, having its minor version
# baked into `lib/python3.N/site-packages` and into pyvenv.cfg.
#
# The two interpreter flags are load-bearing, not hygiene:
#
#   -P  keeps the current directory off sys.path.  A file manager is launched
#       inside arbitrary directories, and without this a directory that merely
#       *contains* an icons.py or a pyte.py shadows the real module -- so
#       Navigator would die on startup in that one directory and nowhere else.
#   -s  drops the user's ~/.local site-packages, so a half-broken pip
#       environment cannot take the system package down with it.
#
# The private directory goes onto sys.path from inside the interpreter, not
# through PYTHONPATH: the environment is inherited by everything Navigator
# starts -- the console's shell and every command typed on the command line --
# so a PYTHONPATH here put Navigator's own pyte, pygments, yaml... in front of
# any python3 the user ran from it.  The user's own PYTHONPATH, if any, passes
# through untouched.  runpy runs the package as `-m' would (sys.argv[0], the
# module as __main__), and `restart_process' re-executes this same command
# line from sys.orig_argv, so a restart finds the directory again.
exec /usr/bin/python3 -sP -c '
import runpy, sys
sys.path.insert(0, "/usr/lib/navigator-fm")
runpy.run_module("navigator", run_name="__main__", alter_sys=True)
' "$@"
