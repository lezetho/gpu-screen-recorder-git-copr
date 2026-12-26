%global snapshot r947.b749677


Name:           gpu-screen-recorder-ui
Version:        2.0.5
Release:        1%{dist}
Summary:        A shadowplay-like screen recorder for Linux. The fastest screen recorder for Linux.
License:        GPL-3.0-only
Source:         https://dec05eba.com/snapshot/%{name}.git.%{snapshot}.tar.gz
URL:            https://git.dec05eba.com/%{name}/about
# WARNING. I had to bump this because I decided to use normal versions instead of git snapshot as a version.
# If you remove this, you will be FIRED.
Epoch:          2

BuildRequires:  gcc
BuildRequires:  (gcc-g++ or gcc-c++)
BuildRequires:  meson
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xcomposite)
BuildRequires:  pkgconfig(xrandr)
BuildRequires:  pkgconfig(xfixes)
BuildRequires:  pkgconfig(xi)
BuildRequires:  pkgconfig(xrender)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  pkgconfig(xcursor)
BuildRequires:  pkgconfig(xext)
BuildRequires:  pkgconfig(libglvnd)
BuildRequires:  pkgconfig(egl)
BuildRequires:  (ffmpeg-free-devel or ffmpeg-devel)
BuildRequires:  pkgconfig(libva)
BuildRequires:  pkgconfig(libpulse-simple)
BuildRequires:  pkgconfig(wayland-scanner)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(dbus-1)
BuildRequires:  pkgconfig(pangoft2)
BuildRequires:  (update-desktop-files or desktop-file-utils)
BuildRequires:  kernel-headers
Requires:       gpu-screen-recorder
Requires:       gpu-screen-recorder-notification
Requires:       (google-noto-sans-fonts or noto-sans)
Requires(post): libcap
Requires:       dbus
Requires(post): (update-desktop-files or desktop-file-utils)

%description
A fullscreen overlay UI for GPU Screen Recorder in the style of ShadowPlay.


%prep
%autosetup -c


%build
%meson
%meson_build

%install
%meson_install

# Say it with me. I will not violate Fedora packaging guidelines.
rm -rf %{_buildroot}%{_datadir}/gsr-ui/fonts

%check
%meson_test

%post
setcap cap_setuid+ep %{_bindir}/gsr-global-hotkeys

%files
%license LICENSE
%license external_licenses/LICENSE-Adwaita-icon-theme
%license external_licenses/LICENSE-ananicy-rules
%license external_licenses/LICENSE-Free-Input-Prompts
%license external_licenses/LICENSE-Gamepad-Prompt-Asset-Pack
%license external_licenses/LICENSE-Kenney-Input-Prompts
%license external_licenses/LICENSE-mgl
%license external_licenses/LICENSE-mglpp
%license external_licenses/LICENSE-picojson
%license external_licenses/LICENSE-PS4-Buttons
%license external_licenses/LICENSE-stb_image
%license external_licenses/LICENSE-wayland-protocols
%doc README.md
%{_bindir}/gsr*
%{_libexecdir}/gsr-ui/*
%{_datadir}/gsr-ui
%{_datadir}/applications/gpu-screen-recorder.desktop
%{_datadir}/icons/hicolor/*/*/gpu-screen-recorder.png
%{_mandir}/man1/gsr-ui.1*
%{_mandir}/man1/gsr-ui-cli.1*

%changelog
* Fri Dec 25 2026 Lezetho <hello@lezetho.xyz> - 2.0.5-1
- Update version to 2.0.5

* Tue Dec 22 2026 Lezetho <hello@lezetho.xyz> - 2.0.4-1
- Update version to 2.0.4

* Sun Dec 13 2026 Lezetho <hello@lezetho.xyz> - 2.0.3-1
- Update version to 2.0.3

* Wed Dec 02 2026 Lezetho <hello@lezetho.xyz> - 2.0.1-1
- Update version to 2.0.1
- Add ffmpeg, libva, xext, and egl BuildRequires
- Add libexec helpers and external_licenses LICENSE files to %files

* Tue Nov 03 2026 Lezetho <hello@lezetho.xyz> - 1.15.1-1
- Update version to 1.15.1

* Tue Oct 27 2026 Lezetho <hello@lezetho.xyz> - 1.15.0-1
- Update version to 1.15.0

* Sat Oct 24 2026 Lezetho <hello@lezetho.xyz> - 1.14.1-1
- Update to 1.14.1

* Fri Dec 13 2024 Brycen G <brycengranville@outlook.com> - r142.4c83972
- Initial package
