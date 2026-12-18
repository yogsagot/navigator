# COPR's "make_srpm" method: COPR clones this repository and runs
#   make -f .copr/Makefile srpm outdir=DIR spec=SPEC
# with the network, then builds the source RPM left in DIR.  SPEC is the one
# the COPR package names: packaging/copr/navigator-fm.spec,
# python-bidi.spec or python-arabic-reshaper.spec.  The work is
# packaging/copr/srpm.sh's.

TOP := $(abspath $(dir $(lastword $(MAKEFILE_LIST)))/..)
outdir ?= $(TOP)/build/copr
spec ?= $(TOP)/packaging/copr/navigator-fm.spec

srpm:
	sh $(TOP)/packaging/copr/srpm.sh "$(spec)" "$(outdir)"

.PHONY: srpm
