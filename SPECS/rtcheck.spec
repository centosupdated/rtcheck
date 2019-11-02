Name: rtcheck
Version: 0.7.7
Release: 6%{?dist}
License: GPL
Summary: Test the running system for real-time capabilities
Group: Development/Tools
Source0: rtcheck-0.7.7.tar.bz2

Patch1: Add-a-systemd-service-file-to-replace-rtcheck.init.patch
BuildRoot: %(mktemp -ud %{_tmppath}/%{name}-%{version}-%{release}-XXXXXX)
BuildRequires: systemd

%description
The rtcheck program is an application that tests the running system for
real-time capabilities. If it identifies all capabilities, it will return an
exit code of 0. If some capabilities are not present, it will return with a
non-zero exit code. This program can be used by real-time-enabled programs
to determine if the environment they are in is suitable for them to run
correctly.

%prep
rm -rf rtcheck
%setup -qn rtcheck
%patch1 -p1

%build
make %{?_smp_mflags}

%install
rm -Rf %{buildroot}
install -D --strip rtcheck %{buildroot}/%{_bindir}/rtcheck
install -p -m 644 -D rtcheck.service %{buildroot}/%{_unitdir}/rtcheck.service

%clean
rm -rf %{buildroot}

%files
%defattr(0644,root,root,0755)
%{_unitdir}/rtcheck.service
%doc README
%defattr(0755,root,root,0755)
%{_bindir}/rtcheck

%changelog
* Fri Aug 14 2015 John Kacur <jkacur@redhat.com> - 0.7.7-6%{dist}
- Fix permissions of rtcheck.service to 644
Resolves:rhbz#1253587

* Mon Jul 06 2015 John Kacur <jkacur@redhat.com> - 0.7.7-5%{dist}
- Add-a-systemd-service-file-to-replace-rtcheck.init
Resolves:rhbz#1162772

* Tue Apr 28 2015 John Kacur <jkacur@redhat.com> - 0.7.7-4%{dist}
- Require redhat-lsb-core
Resolves: rhbz#1169736

* Mon Nov 10 2014 John Kacur <jkacur@redhat.com> - 0.7.7-3%{dist}
- Rebuild for rhel-7.1
Resolves: rhbz#1151570

* Thu Nov 06 2014 John Kacur <jkacur@redhat.com> - 0.7.7-2%{dist}
- Rebuild for rt-rhel-7.1
Resolves: rhbz#1151570

* Fri Nov 08 2013 Clark Williams <williams@redhat.com> - 0.7.7-1%{dist}
- added reports to verbose output

* Thu May 12 2011 Clark Williams <williams@redhat.com> - 0.7.6-3%{dist}
- updated %description section per BZ 661896

* Mon Jan 31 2011 Clark Williams <williams@redhat.com> - 0.7.6-2%{dist}
- initial MRG 2.0 build

* Wed Dec  1 2010 Clark Williams <williams@redhat.com> - 0.7.6-1%{?dist}
- updated source tarball from IBM

* Fri Aug 14 2009 Luis Claudio R. Goncalves <lgoncalv@redhat.com> - 0.7.4-3%{?dist}
- rtcheck fails to detect PREEMPT_RT on MRG RT V2 (Sripathi Kodi) [516194]

* Thu Oct 23 2008 Clark Williams <williams@redhat.com> - 0.7.4-2%{?dist}
- rebuilt using tarball supplied by IBM

* Tue Oct 21 2008 Clark Williams <williams@redhat.com> - 0.7.4-1%{?dist}
- updated rtcheck.c from IBM

* Thu Jul 19 2007 Arnaldo Carvalho de Melo <acme@redhat.com> - 0.6.4-2%{?dist}
- Moved rtcheck from /sbin to /usr/bin, as requested on bz#248557

* Thu Jun  7 2007 Arnaldo Carvalho de Melo <acme@redhat.com> - 0.6.4-1%{?dist}
- initial packaging
