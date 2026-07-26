%global  kde_version 25.04.3
%global  kf6_version 6.18.0

Name:       olm
Version:    3.2.16
Release:    1%{?dist}
License:    Apache-2.0
Summary:    Implementation of the olm and megolm cryptographic ratchets
Url:        https://gitlab.matrix.org/matrix-org/olm
Source0:    %{name}-%{version}.tar.bz2

Patch24:     PR24-optionally_use_OpenSSL_or_LibreSSL_instead_of_bundled_crypto-algorithms.patch

BuildRequires: gcc-c++
BuildRequires: cmake

BuildRequires: pkgconfig(openssl)

%description
%{summary}.

%package devel
Summary: Development files for %{name}
Requires: %{name} = %{version}-%{release}

%description devel
%{summary}.

%prep
%autosetup -p1 -n %{name}-%{version}/upstream

%build
%cmake \
  -DSAILFISHOS=ON \
  -DOLM_USE_OPENSSL=ON \
  -DOLM_TESTS=OFF \
  %{nil}

%cmake_build

%install
%cmake_install

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%{_libdir}/libolm.so.*

%files devel
%license LICENSE
%{_includedir}/olm/
%{_libdir}/cmake/Olm/
%{_libdir}/pkgconfig/olm.pc
%{_libdir}/libolm.so
