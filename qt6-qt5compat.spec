# Note on packaging .cmake files for plugins:
# Base Qt6${component}Config.cmake file includes all existing Qt6${component}_*Plugin.cmake
# files, which trigger check for presence of plugin module in filesystem.
# Thus, for plugins separated into subpackages, we package plugins .cmake file
# together with module, and the rest of .cmake files in appropriate -devel subpackage.
#
# TODO:
# - lipi bcond/BRs?
# - -doc/-doc-qch mess: make packages per library (then split qt6-doc and qt6-doc-qch) or per submodule (like in qt5)?
# - move files out of Qt6Qml/Qt6Qml-devel to packages they belong to
# - build qtopenapi component (BR: maven)
#
# Conditional build:
# -- build targets
%bcond_without	doc				# Documentation
# -- build system
%bcond_with	samurai				# use ninja instead of samurai

# cmake autogen (moc/uic/rcc) spawns many threads per job; on high-core
# machines this exhausts RLIMIT_NPROC and aborts the build. Cap to 16.
%define		_smp_ncpus_max	16

%define		icu_abi		78
%define		next_icu_abi	%(echo $((%{icu_abi} + 1)))

Summary:	Qt6 Qt5Compat libraries
Summary(pl.UTF-8):	Biblioteki Qt6 Qt5Compat
Name:		qt6-qt5compat
Version:	6.12.1
Release:	0.1
License:	LGPL v3 or GPL v2 or GPL v3 or commercial
Group:		X11/Libraries
Source0:	https://download.qt.io/official_releases/qt/6.12/%{version}/submodules/qt5compat-everywhere-src-%{version}.tar.xz
# Source0-md5:	81a72104cf0aa574e951a3879a4399e1
URL:		https://www.qt.io/
BuildRequires:	EGL-devel
BuildRequires:	GConf2-devel
BuildRequires:	OpenGL-devel
BuildRequires:	Vulkan-Loader-devel
BuildRequires:	alsa-lib-devel
BuildRequires:	at-spi2-core-devel
BuildRequires:	bluez-libs-devel
# qdoc
BuildRequires:	clang-devel
BuildRequires:	cmake >= 3.22
BuildRequires:	dbus-devel >= 1.2
BuildRequires:	double-conversion-devel
BuildRequires:	ffmpeg-devel
BuildRequires:	flite-devel
BuildRequires:	fontconfig-devel
BuildRequires:	freetype-devel >= 2.2.0
BuildRequires:	gdb
BuildRequires:	glib2-devel >= 1:2.32.0
BuildRequires:	grpc-devel
BuildRequires:	gstreamer-devel >= 1.0
BuildRequires:	gstreamer-gl-devel >= 1.0
BuildRequires:	gstreamer-plugins-bad-devel >= 1.0
BuildRequires:	gstreamer-plugins-base-devel >= 1.0
BuildRequires:	gypsy-devel
BuildRequires:	harfbuzz-devel >= 4.3.0
BuildRequires:	harfbuzz-subset-devel >= 4.3.0
BuildRequires:	hunspell-devel
BuildRequires:	jasper-devel
BuildRequires:	lcms2-devel
BuildRequires:	libb2-devel
# see dependency on libicu version below
BuildRequires:	libicu-devel < %{next_icu_abi}
BuildRequires:	libicu-devel >= %{icu_abi}
BuildRequires:	libjpeg-devel
BuildRequires:	libmng-devel
BuildRequires:	libpng-devel >= 2:1.6.0
BuildRequires:	libstdc++-devel >= 6:10
BuildRequires:	liburing-devel
BuildRequires:	libva-devel
BuildRequires:	libwebp-devel
BuildRequires:	libxcb-devel >= 1.12
BuildRequires:	libxml2-devel
BuildRequires:	minizip-devel
BuildRequires:	mtdev-devel
%{!?with_samurai:BuildRequires:	ninja >= 1.7.2}
BuildRequires:	openssl-devel >= 1.1.1
BuildRequires:	opus-devel >= 1.3.1
BuildRequires:	pciutils-devel
BuildRequires:	pcre2-16-devel >= 10.20
BuildRequires:	pcsc-lite-devel
BuildRequires:	pipewire-devel >= 0.3
BuildRequires:	pkgconfig
BuildRequires:	poppler-cpp-devel
BuildRequires:	protobuf-c-devel
BuildRequires:	protobuf-devel
BuildRequires:	pulseaudio-devel
BuildRequires:	python3 >= 1:3.8
BuildRequires:	python3-devel-tools
BuildRequires:	python3-html5lib
BuildRequires:	python3-modules >= 1:3.8
BuildRequires:	re2-devel >=  20230601
BuildRequires:	rpm-build >= 4.6
BuildRequires:	rpmbuild(macros) >= 2.047
%{?with_samurai:BuildRequires:	samurai}
BuildRequires:	sed >= 4.0
BuildRequires:	snappy-devel
BuildRequires:	speech-dispatcher-devel
BuildRequires:	tar >= 1:1.22
BuildRequires:	udev-devel
BuildRequires:	wayland-devel >= 1.15
BuildRequires:	xcb-util-cursor-devel >= 0.1.1
BuildRequires:	xcb-util-devel >= 0.1.1
BuildRequires:	xcb-util-image-devel >= 0.3.9
BuildRequires:	xcb-util-keysyms-devel >= 0.3.9
BuildRequires:	xcb-util-renderutil-devel >= 0.3.9
BuildRequires:	xcb-util-wm-devel >= 0.3.9
BuildRequires:	xorg-lib-libICE-devel
BuildRequires:	xorg-lib-libSM-devel
BuildRequires:	xorg-lib-libX11-devel
BuildRequires:	xorg-lib-libXcursor-devel
BuildRequires:	xorg-lib-libXext-devel
BuildRequires:	xorg-lib-libXfixes-devel
BuildRequires:	xorg-lib-libXi-devel
BuildRequires:	xorg-lib-libXinerama-devel
BuildRequires:	xorg-lib-libXrandr-devel
BuildRequires:	xorg-lib-libXrender-devel >= 0.6
BuildRequires:	xorg-lib-libxkbcommon-devel >= 0.9.0
BuildRequires:	xorg-lib-libxkbcommon-x11-devel >= 0.9.0
BuildRequires:	xz
BuildRequires:	zlib-devel >= 1.0.8
BuildRequires:	zstd-devel >= 1.3
BuildRequires:	Qt6Core-devel = %{version}
BuildRequires:	Qt6Gui-devel = %{version}
BuildRequires:	Qt6Network-devel = %{version}
BuildRequires:	Qt6Quick-devel = %{version}
BuildRequires:	Qt6ShaderTools-devel = %{version}
BuildRequires:	Qt6Widgets-devel = %{version}
BuildRequires:	Qt6Xml-devel = %{version}
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%define		filterout	-flto

%define		qt6dir		%{_libdir}/qt6

%description
Qt6 Qt5Compat libraries.

%description -l pl.UTF-8
Biblioteki Qt6 Qt5Compat.

%package -n Qt6Qt5Compat
Summary:	Qt6 Qt5Compat libraries
Summary(pl.UTF-8):	Biblioteki Qt6 Qt5Compat
Group:		Libraries
Requires:	Qt6Core = %{version}

%description -n Qt6Qt5Compat
Qt6 Qt5Compat libraries.

%description -n Qt6Qt5Compat -l pl.UTF-8
Biblioteki Qt6 Qt5Compat.

%package -n Qt6Qt5Compat-devel
Summary:	Qt6 Qt5Compat libraries - development files
Summary(pl.UTF-8):	Biblioteki Qt6 Qt5Compat - pliki programistyczne
Group:		Development/Libraries
Requires:	Qt6Core-devel = %{version}
Requires:	Qt6Qt5Compat = %{version}

%description -n Qt6Qt5Compat-devel
Qt6 Qt5Compat libraries - development files.

%description -n Qt6Qt5Compat-devel -l pl.UTF-8
Biblioteki Qt6 Qt5Compat - pliki programistyczne.

%package -n Qt6Qt5Compat-doc
Summary:	Qt6 Qt5Compat documentation in HTML format
Summary(pl.UTF-8):	Dokumentacja do bibliotek Qt6 Qt5Compat w formacie HTML
Group:		Documentation
Requires:	qt6-doc-common = %{version}
BuildArch:	noarch

%description -n Qt6Qt5Compat-doc
Qt6 Qt5Compat documentation in HTML format.

%description -n Qt6Qt5Compat-doc -l pl.UTF-8
Dokumentacja do bibliotek Qt6 Qt5Compat w formacie HTML.

%package -n Qt6Qt5Compat-doc-qch
Summary:	Qt6 Qt5Compat documentation in QCH format
Summary(pl.UTF-8):	Dokumentacja do bibliotek Qt6 Qt5Compat w formacie QCH
Group:		Documentation
Requires:	qt6-doc-common = %{version}
BuildArch:	noarch

%description -n Qt6Qt5Compat-doc-qch
Qt6 Qt5Compat documentation in QCH format.

%description -n Qt6Qt5Compat-doc-qch -l pl.UTF-8
Dokumentacja do bibliotek Qt6 Qt5Compat w formacie QCH.

%package -n Qt6Qt5Compat-examples
Summary:	Examples for Qt6 Qt5Compat library
Summary(pl.UTF-8):	Przykłady do biblioteki Qt6 Qt5Compat
Group:		X11/Development/Libraries
BuildArch:	noarch

%description -n Qt6Qt5Compat-examples
Examples for Qt6 Qt5Compat library.

%description -n Qt6Qt5Compat-examples -l pl.UTF-8
Przykłady do biblioteki Qt6 Qt5Compat.

%prep
%setup -q -n qt5compat-everywhere-src-%{version}
%build
# Make sure arg-less sub-invocations will follow our parallel build setting
export CMAKE_BUILD_PARALLEL_LEVEL="%__jobs"
%{?with_samurai:export SAMUFLAGS="%{_smp_mflags}"}
export VERBOSE=1
export CFLAGS="%{rpmcflags}"
export CXXFLAGS="%{rpmcxxflags}"
export LDFLAGS="%{rpmldflags}"

%cmake -B build \
	-GNinja \
	-DBUILD_SHARED_LIBS=ON \
	-DBUILD_WITH_PCH=%{__ON_OFF pch} \
	%{?with_samurai:-DCMAKE_MAKE_PROGRAM:FILEPATH=/usr/bin/samu} \
	-DCMAKE_INSTALL_PREFIX=%{_prefix} \
	-DINSTALL_ARCHDATADIR=%{qt6dir} \
	-DINSTALL_BINDIR=%{qt6dir}/bin \
	-DINSTALL_LIBDIR=%{_libdir} \
	-DINSTALL_LIBEXECDIR=%{qt6dir}/libexec \
	-DINSTALL_DATADIR=%{_datadir}/qt6 \
	-DINSTALL_DOCDIR=%{_docdir}/qt6-doc \
	-DINSTALL_INCLUDEDIR=%{_includedir}/qt6 \
	-DINSTALL_EXAMPLESDIR=%{_examplesdir}/qt6 \
	-DINSTALL_MKSPECSDIR=%{qt6dir}/mkspecs \
	-DINSTALL_PLUGINSDIR=%{qt6dir}/plugins \
	-DINSTALL_QMLDIR=%{qt6dir}/qml \
	-DINSTALL_SYSCONFDIR=%{_sysconfdir}/qt6 \
	-DINSTALL_TRANSLATIONSDIR=%{_datadir}/qt6/translations \
	%{?with_samurai:-DNinja_EXECUTABLE:FILEPATH=/usr/bin/samu} \
	-DQT_BUILD_EXAMPLES=OFF \
	-DQT_DISABLE_RPATH=TRUE \
	-DQT_NO_FEATURE_AUTO_RESET=ON \
	-DQT_GENERATE_SBOM:BOOL=OFF \
	-DQT_FEATURE_icu=ON \
	-DQT_FEATURE_system_doubleconversion=ON

%{__cmake} --build build --verbose %{_smp_mflags}

%if %{with doc}
%{__cmake} --build build --target docs --verbose %{_smp_mflags}
%endif

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT{%{_sysconfdir}/qt6,%{_bindir},%{_pkgconfigdir},%{qt6dir}/libexec}

DESTDIR=$RPM_BUILD_ROOT %{__cmake} --install build/

%if %{with doc}
DESTDIR=$RPM_BUILD_ROOT %{__cmake} --build build/ --target install_docs
%endif

# kill unnecessary -L%{_libdir} from *.prl, *.pc
%{__sed} -i -e "s,-L%{_libdir} \?,,g" \
	$RPM_BUILD_ROOT%{_libdir}/*.prl \
	$RPM_BUILD_ROOT%{_pkgconfigdir}/*.pc

mkdir -p $RPM_BUILD_ROOT%{_examplesdir}/%{name}
cp -a examples/* $RPM_BUILD_ROOT%{_examplesdir}/%{name}

%clean
rm -rf $RPM_BUILD_ROOT

%post	-n Qt6Qt5Compat -p /sbin/ldconfig
%postun	-n Qt6Qt5Compat -p /sbin/ldconfig

%files -n Qt6Qt5Compat
%defattr(644,root,root,755)
%{_libdir}/libQt6Core5Compat.so.*.*.*
%ghost %{_libdir}/libQt6Core5Compat.so.6
%dir %{qt6dir}/qml/Qt5Compat
%dir %{qt6dir}/qml/Qt5Compat/GraphicalEffects
%{qt6dir}/qml/Qt5Compat/GraphicalEffects/*.qml
%{qt6dir}/qml/Qt5Compat/GraphicalEffects/libqtgraphicaleffectsplugin.so
%{qt6dir}/qml/Qt5Compat/GraphicalEffects/qtgraphicaleffectsplugin.qmltypes
%{qt6dir}/qml/Qt5Compat/GraphicalEffects/qmldir
%dir %{qt6dir}/qml/Qt5Compat/GraphicalEffects/private
%{qt6dir}/qml/Qt5Compat/GraphicalEffects/private/*.qml
%{qt6dir}/qml/Qt5Compat/GraphicalEffects/private/libqtgraphicaleffectsprivateplugin.so
%{qt6dir}/qml/Qt5Compat/GraphicalEffects/private/plugins.qmltypes
%{qt6dir}/qml/Qt5Compat/GraphicalEffects/private/qmldir

%files -n Qt6Qt5Compat-devel
%defattr(644,root,root,755)
%{_libdir}/libQt6Core5Compat.so
%{_libdir}/libQt6Core5Compat.prl
%{qt6dir}/metatypes/qt6core5compat_metatypes.json
%{_includedir}/qt6/QtCore5Compat
%{_pkgconfigdir}/Qt6Core5Compat.pc
%{_libdir}/cmake/Qt6BuildInternals/StandaloneTests/Qt5CompatTestsConfig.cmake
%{_libdir}/cmake/Qt6Core5Compat
%{_libdir}/cmake/Qt6Core5CompatPrivate
%{_libdir}/cmake/Qt6/FindWrapIconv.cmake
%{_libdir}/cmake/Qt6Qml/QmlPlugins/Qt6qtgraphicaleffectsplugin*.cmake
%{_libdir}/cmake/Qt6Qml/QmlPlugins/Qt6qtgraphicaleffectsprivate*.cmake
%{qt6dir}/mkspecs/modules/qt_lib_core5compat.pri
%{qt6dir}/mkspecs/modules/qt_lib_core5compat_private.pri
%{qt6dir}/modules/Core5Compat.json

%if %{with doc}
%files -n Qt6Qt5Compat-doc
%defattr(644,root,root,755)
%{_docdir}/qt6-doc/qtcore5compat
%{_docdir}/qt6-doc/qtgraphicaleffects5compat

%files -n Qt6Qt5Compat-doc-qch
%defattr(644,root,root,755)
%{_docdir}/qt6-doc/qtcore5compat.qch
%{_docdir}/qt6-doc/qtgraphicaleffects5compat.qch
%endif

%files -n Qt6Qt5Compat-examples
%defattr(644,root,root,755)
%{_examplesdir}/%{name}
