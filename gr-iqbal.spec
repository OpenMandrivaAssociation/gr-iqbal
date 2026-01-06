%define major 3
%define devname %mklibname gr-iqbal -d

%define gitdate 20260106
%define gitcommit 6782a1f934bc6c3bd293d34ab7453a85b00f4fab

%global git_short_commit %(echo %{gitcommit} | cut -c -8)
%global git_suffix %{gitdate}git%{git_short_commit}

Name:		gr-iqbal
Version:	0.38.3~^%{git_suffix}
Release:	1
Summary:	GNURadio block for suppressing IQ imbalance
#URL:		https://gitea.osmocom.org/sdr/gr-iqbal
URL:		https://github.com/osmocom/gr-iqbal
License:	GPL-3.0-or-later
Group:		System/Libraries
Source0:	%{name}-%{gitdate}-%{gitcommit}.tar.zst
Patch0:		gr-iqbal-boost.patch

BuildSystem:	cmake
BuildRequires:	boost-devel
BuildRequires:	cmake
BuildRequires:	cmake(boost_numpy)
BuildRequires:	doxygen
BuildRequires:	gnuradio-pmt-devel
BuildRequires:	gnuradio-utils
BuildRequires:	graphviz
BuildRequires:	ninja
BuildRequires:	pkgconfig
BuildRequires:	pkgconfig(fftw3f) >= 3.2
BuildRequires:	pkgconfig(gmp)
BuildRequires:	pkgconfig(gmpxx)
BuildRequires:	pkgconfig(gnuradio-runtime)
BuildRequires:	pkgconfig(libunwind-llvm)
BuildRequires:	pkgconfig(libosmodsp)
BuildRequires:	pkgconfig(orc-0.4)
BuildRequires:	pkgconfig(pybind11)
BuildRequires:	pkgconfig(python)
BuildRequires:	pkgconfig(spdlog)
BuildRequires:	pkgconfig(volk) >= 3.2

%description
This GNURadio block can suppress IQ imbalance in the RX path of
quadrature receivers.

%package -n %{devname}
Summary:	Development files for %{name}
Group:		Development/C
Requires:	%{name} = %{EVRD}
Suggests:	%{name}-doc = %{EVRD}

%description -n %{devname}
Development files (Headers etc.) for %{name}.

%package -n python-%{name}
Summary:	Python bindings for %{name}
Group:		Development/Libraries/Python
Requires:	%{name} = %{EVRD}

%description -n python-%{name}
Python bindings for %{name}.

%package doc
Summary:	Documentation for %{name}
Group:		Documentation/Other
Requires:	%{name} = %{EVRD}
BuildArch:	noarch

%description doc
Documentation for %{name} module for GNU Radio.

%prep
%autosetup -n %{name}-%{gitdate}-%{gitcommit} -p1

%build
export LDFLAGS="%{ldflags} -lpython%{pyver}"
%global _cmake_module_linker_flags_extra -lpython%{pyver}
%cmake \
	-DGR_PKG_DOC_DIR=%{_docdir}/%{name} \
	-DENABLE_DOXYGEN=ON \
	-G Ninja
%ninja_build

%install
%ninja_install -C build
# Fix docs location
mkdir -p %{buildroot}%{_docdir}
mv %{buildroot}%{_datadir}/doc/gr-iqbalance %{buildroot}%{_docdir}/%{name}

%post   -n %{name} -p /sbin/ldconfig
%postun -n %{name} -p /sbin/ldconfig

%files
%exclude %{_docdir}/%{name}/html
%exclude %{_docdir}/%{name}/xml
%license COPYING
%{_datadir}/gnuradio/grc/blocks/iqbalance*.yml
%{_libdir}/libgnuradio-iqbalance.so.%{major}*

%files -n %{devname}
%{_includedir}/gnuradio/iqbalance/
%{_libdir}/libgnuradio-iqbalance.so
%{_libdir}/cmake/gnuradio/*.cmake

%files -n python-%{name}
%{python_sitearch}/gnuradio/iqbalance

%files doc
%doc %{_docdir}/%{name}/html
%doc %{_docdir}/%{name}/xml

