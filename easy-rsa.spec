Summary:	Small RSA key management package
Summary(pl.UTF-8):	Mały pakiet do zarządzania kluczami RSA
Name:		easy-rsa
Version:	3.2.6
Release:	3
License:	GPL v2
Group:		Applications/Networking
Source0:	https://github.com/OpenVPN/easy-rsa/releases/download/v%{version}/EasyRSA-%{version}.tgz
# Source0-md5:	97a54d10bbdde2ace580fe54882f3719
URL:		https://github.com/OpenVPN/easy-rsa
Requires:	awk
Requires:	coreutils
Requires:	grep
Requires:	openssl-tools
Requires:	sed
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
This is a small RSA key management package, based on the openssl
command line tool, that can be found in the easy-rsa subdirectory of
the OpenVPN distribution. While this tool is primary concerned with
key management for the SSL VPN application space, it can also be used
for building web certificates.

%description -l pl.UTF-8
To jest mały pakiet do zarządzania kluczami RSA, oparty na narzędziu
linii poleceń openssl. Pakiet ten pochodzi z podkatalogu easy-rsa
dystrybucji OpenVPN.

%prep
%setup -q -n EasyRSA-%{version}

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT{%{_bindir},%{_datadir}/easy-rsa/x509-types,%{_sysconfdir}/easy-rsa}

install -p easyrsa $RPM_BUILD_ROOT%{_bindir}/easyrsa
cp -p openssl-easyrsa.cnf $RPM_BUILD_ROOT%{_datadir}/easy-rsa/openssl-easyrsa.cnf
cp -p vars.example $RPM_BUILD_ROOT%{_datadir}/easy-rsa/vars.example
cp -p x509-types/* $RPM_BUILD_ROOT%{_datadir}/easy-rsa/x509-types

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc COPYING.md ChangeLog README.md README.quickstart.md doc gpl-2.0.txt
%dir %{_sysconfdir}/easy-rsa
%attr(755,root,root) %{_bindir}/easyrsa
%dir %{_datadir}/easy-rsa
%{_datadir}/easy-rsa/openssl-easyrsa.cnf
%{_datadir}/easy-rsa/vars.example
%dir %{_datadir}/easy-rsa/x509-types
%{_datadir}/easy-rsa/x509-types/*
