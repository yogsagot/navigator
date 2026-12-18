# python-bidi for Fedora, which does not package it, built in navigator-fm's
# COPR project.  0.4.2, the last pure-Python release: 0.5 and later build a
# Rust extension, which would need its crates vendored to build offline, and
# Navigator uses only the pure-Python bidi.algorithm that both carry.

Name:           python-bidi
Version:        0.4.2
Release:        1%{?dist}
Summary:        Pure-Python implementation of the Unicode Bidirectional Algorithm
License:        LGPL-3.0-or-later
URL:            https://github.com/MeirKriheli/python-bidi
Source0:        %{pypi_source python-bidi}
BuildArch:      noarch

BuildRequires:  python3-devel

%global _description %{expand:
python-bidi implements the Unicode Bidirectional Algorithm (UAX #9) in pure
Python: it puts Hebrew and Arabic text into the order it is displayed in.}

%description %_description

%package -n python3-bidi
Summary:        %{summary}

%description -n python3-bidi %_description

%prep
%autosetup -n python-bidi-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files bidi

%check
%pyproject_check_import
%{py3_test_envvars} %{python3} -m unittest discover -v

%files -n python3-bidi -f %{pyproject_files}
%license COPYING COPYING.LESSER
%doc README.rst CHANGELOG.rst
%{_bindir}/pybidi

%changelog
* Fri Dec 18 2026 Juris Krumgolds <juris.krumgolds@gmail.com> - 0.4.2-1
- Packaged for navigator-fm's COPR
