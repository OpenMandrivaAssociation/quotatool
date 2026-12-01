Summary:	Utility for setting filesystem quotas from the command line
Name:		quotatool
Version:	1.8.0
Release:	1
License:	GPL
Group:		System/Configuration/Other
URL:		https://github.com/ekenberg/quotatool
Source0:	https://github.com/ekenberg/quotatool/archive/v%{version}/%{name}-%{version}.tar.gz

BuildRequires:	autoconf
BuildRequires:	automake
BuildRequires:	make
%description
Quotatool is a utility to set filesystem quotas from the commandline. Most
quota-utilities are interactive, requiring manual intervention from the user.
Quotatool on the other hand is not, making it suitable for use in scripts and
other non-interactive situations.

%prep

%setup -q

%build
%configure
%make

%install

install -d %{buildroot}%{_bindir}
install -d %{buildroot}%{_mandir}/man8

%makeinstall

%files
%doc COPYING README.md INSTALL AUTHORS ChangeLog
%{_bindir}/*
%{_mandir}/*/*

