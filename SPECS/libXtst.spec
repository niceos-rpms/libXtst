%bcond_with     32bit

Name:           libXtst
Version:        1.2.5
Release:        1%{?dist}
Summary:        X11 library for testing and monitoring user input
Summary(ru):    Библиотека X11 для тестирования и мониторинга ввода пользователя
License:        MIT
URL:            http://www.x.org
Source0:        http://ftp.x.org/pub/individual/lib/%{name}-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  libXi-devel
BuildRequires:  proto

Requires:       libX11
Requires:       libXext
Requires:       libXi

%description
libXtst provides X11 extensions for testing and monitoring keyboard and pointer
input. It can be used to record and replay user actions, which is useful for
automated testing of graphical applications.

%description -l ru
libXtst предоставляет расширения X11 для тестирования и мониторинга ввода с
клавиатуры и мыши. Библиотека позволяет записывать и воспроизводить действия
пользователя, что полезно для автоматизации тестирования графических приложений.

%package devel
Summary:        Development files for the libXtst library
Summary(ru):    Разработка приложений с использованием библиотеки libXtst
Requires:       %{name} = %{version}-%{release}
Requires:       libXi-devel

%description -n %{name}-devel
The %{name}-devel package contains header files and development libraries
required to build applications that use libXtst.

%description -l ru -n %{name}-devel
Подпакет %{name}-devel содержит заголовочные файлы и библиотеки разработки,
необходимые для сборки приложений, использующих libXtst.

%if %{with 32bit}
%package_32bit
%endif

%prep
%autosetup

%build
mkdir -pv build64
pushd build64
%configure64 --disable-static
%make_build
popd

%if %{with 32bit}
mkdir -pv build32
pushd build32
%configure32 --disable-static
%make_build
popd
%endif

%install
%make64_install
%if %{with 32bit}
%make32_install
%endif

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%defattr(-,root,root)
%{_libdir}/*.so.*

%files devel
%defattr(-,root,root)
%{_includedir}/*
%{_libdir}/*.so
%{_libdir}/pkgconfig
%{_datadir}/*

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 1.2.5-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
