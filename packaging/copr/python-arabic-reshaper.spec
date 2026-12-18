# arabic-reshaper for Fedora, which does not package it, built in
# navigator-fm's COPR project.  Its tests are not in the sdist, so %check
# imports it.

Name:           python-arabic-reshaper
Version:        3.1.0
Release:        1%{?dist}
Summary:        Reconstruct Arabic text for applications that do not shape it
License:        MIT
URL:            https://github.com/mpcabd/python-arabic-reshaper
Source0:        %{pypi_source arabic_reshaper}
BuildArch:      noarch

BuildRequires:  python3-devel

%global _description %{expand:
arabic-reshaper gives each Arabic letter the contextual form its neighbours
call for, and joins ligatures, for terminals and other programs that show
Arabic text without shaping it themselves.}

%description %_description

%package -n python3-arabic-reshaper
Summary:        %{summary}

%description -n python3-arabic-reshaper %_description

%prep
%autosetup -n arabic_reshaper-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files arabic_reshaper

%check
%pyproject_check_import

%files -n python3-arabic-reshaper -f %{pyproject_files}
%license LICENSE
%doc README.md

%changelog
* Fri Dec 18 2026 Juris Krumgolds <juris.krumgolds@gmail.com> - 3.1.0-1
- Packaged for navigator-fm's COPR
