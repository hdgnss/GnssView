Name:           gnssview
Version:        0.1.8
Release:        1%{?dist}
Summary:        Qt desktop GNSS client for real-time telemetry, sky view, and logs

License:        MIT
URL:            https://github.com/hdgnss/GnssView
Source0:        %{url}/archive/V%{version}/GnssView-%{version}.tar.gz

BuildRequires:  cmake >= 3.21
BuildRequires:  desktop-file-utils
BuildRequires:  gcc-c++
BuildRequires:  appstream
BuildRequires:  ninja-build
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Qt6Network)
BuildRequires:  cmake(Qt6Qml)
BuildRequires:  cmake(Qt6Quick)
BuildRequires:  cmake(Qt6QuickControls2)
BuildRequires:  cmake(Qt6SerialPort)
BuildRequires:  cmake(Qt6Widgets)

Requires:       hicolor-icon-theme
Requires:       qt6-qtdeclarative%{?_isa}
Requires:       qt6-qtsvg%{?_isa}

%description
GnssView is an open-source Qt desktop client for monitoring, analyzing, and
recording GNSS receiver streams across UART, TCP, UDP, and transport plugins,
featuring real-time sky view, signal spectrum, deviation map, and world map
telemetry.

%prep
%autosetup -n GnssView-%{version} -p1

%build
%cmake -G Ninja \
    -DCMAKE_BUILD_TYPE=Release
%cmake_build

%install
%cmake_install

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/com.hdgnss.GnssView.desktop
appstreamcli validate --no-net %{buildroot}%{_datadir}/metainfo/com.hdgnss.GnssView.metainfo.xml
%{__cmake_builddir}/GnssViewRegression

%files
%license %{_datadir}/licenses/%{name}/LICENSE
%doc README.md
%{_bindir}/GnssView
%{_libexecdir}/GnssView/
%{_datadir}/applications/com.hdgnss.GnssView.desktop
%{_datadir}/metainfo/com.hdgnss.GnssView.metainfo.xml
%{_datadir}/icons/hicolor/128x128/apps/GnssView.png
%{_datadir}/icons/hicolor/256x256/apps/GnssView.png
%{_datadir}/icons/hicolor/512x512/apps/GnssView.png
%{_datadir}/pixmaps/GnssView.png

%changelog
* Wed Dec 02 2026 HDGNSS <wayne.guo@hdgnss.com> - 0.1.8-1
- Polish UART dropdowns/layout and add 1M/2M/3M baud options
- Add Linux distro detection (RPM vs DEB) in UpdateChecker
- Optimize Linux AppStream metadata, MIT license declaration, and hicolor icons
