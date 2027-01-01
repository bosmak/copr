%global debug_package %{nil}
# Upstream ships prebuilt binaries: the AppImage bundles the Qt, the OCCT
# and the Cycles libraries of the application, and they are stripped
# already. Re-running strip on them would mutate the ELF section
# metadata and diverge from upstream's released bytes; disabling it keeps
# the shipped files as they were built.
%global __strip /bin/true

# The AppImage bundles its own copies of the libraries of the graphical
# stack and of the CAD kernel. They are shipped in the private directory
# of the package, where the runpath of the binaries finds them, so the
# automatic dependency generator must not turn them into requires that
# only this package provides, nor into provides that would shadow the
# ones of the system.
%global mitcad_private_libs (libTK|libQt6|libOpen(ColorIO|EXR|ImageDenoise|ImageIO)|libI(ex|math|lmThread)|libxkbcommon|libxcb-|libbrotli|libbz2|libcap|libdbus-|libdeflate|libembree|libgcrypt|libgssapi_krb5|libicu|libjpeg|libk5crypto|libkeyutils|libkrb5|liblz4|liblzma|libminizip|libopenjph|libpng16|libsystemd|libtbb|libtiff|libyaml-cpp|libzstd).*
%global __requires_exclude ^%{mitcad_private_libs}$
%global __provides_exclude ^%{mitcad_private_libs}$

Name:           mitcad
Version:        0.100.0
Release:        1%{?dist}
Summary:        Parametric 3D CAD with a design history
License:        MIT
URL:            https://mitcad.org
# Upstream publishes the application as an AppImage only. It is unpacked
# at build time and repacked with Fedora's directory layout, so the
# application is installed as a normal package instead of a
# self-mounting blob.
#
# The name of the asset carries the version without the "v" of the tag,
# so it has to be fixed here when upstream renames it again.
Source0:        https://github.com/mitcad/Mitcad/releases/download/v%{version}/Mitcad-%{version}-x86_64.AppImage

# The application is a Qt one: it draws with OpenGL and it talks to the
# print service of the desktop. The build needs the libraries of the
# graphical stack of the system, so the automatic dependency generator
# can resolve them.
BuildRequires:  cups-libs
BuildRequires:  expat
BuildRequires:  fontconfig
BuildRequires:  freetype
BuildRequires:  glib2
BuildRequires:  libcom_err
BuildRequires:  libglvnd-egl
BuildRequires:  libglvnd-glx
BuildRequires:  libglvnd-opengl
BuildRequires:  libgpg-error
BuildRequires:  libwayland-client
BuildRequires:  libwayland-cursor
BuildRequires:  libwayland-egl
BuildRequires:  libX11
BuildRequires:  libX11-xcb
BuildRequires:  libxcb
BuildRequires:  openssl-libs

# The TLS of the application goes through the OpenSSL of the system, so
# that the crypto policy of the distribution applies to it.
Requires:       openssl-libs

# The 3D view needs a GL driver. The software renderer of Mesa is enough
# when there is no hardware acceleration.
Recommends:     mesa-dri-drivers
# The helpers that refresh the caches of the desktop entry, of the MIME
# types and of the icons are used by the post-install scriptlet.
Requires(post): desktop-file-utils
Requires(post): gtk-update-icon-cache
Requires(post): shared-mime-info

# Upstream only publishes x86_64 Linux builds.
ExclusiveArch:  x86_64

%description
MitCad is a parametric 3D CAD application: it sketches, constrains and
builds solids on a parametric feature timeline, and it cuts them for the
machines of a workshop.

It is a Qt application: it runs on the desktop, over X11 or Wayland.

The package ships the desktop application, its command line interface
(the same model, driven by the options, for the scripts and the AI
assistants), the thumbnailer of the file managers, the desktop entry, the
icons and the MIME types of the upstream.

This is built from the AppImage published by upstream: the binaries and
the data of the application are the very same ones the AppImage ships.

%prep
# Upstream publishes no checksum list for its releases, so the AppImage
# is fetched over TLS from the official release page. Its digest is
# recorded in the changelog.

# Unpack the AppImage. The runtime extracts its own payload, so no FUSE
# is needed in the build root.
chmod +x %{SOURCE0}
%{SOURCE0} --appimage-extract

%build
# Nothing to build — we ship upstream's prebuilt binaries verbatim.

%install
# The application looks for its data next to its binary: the libraries
# and the plugins of Qt in the "lib" and the "plugins" directories, its
# own data (the languages, the fonts and the textures) in
# "share/mitcad", and the kernels of the renderer in "lib/mitcad/cycles".
# The layout of the AppImage is kept under the private directory of the
# package, so the application finds its data wherever it is installed.
install -d %{buildroot}%{_libexecdir}/mitcad/{bin,lib,plugins,share}
install -d %{buildroot}%{_bindir}
cp -a squashfs-root/usr/bin/. %{buildroot}%{_libexecdir}/mitcad/bin/
cp -a squashfs-root/usr/lib/. %{buildroot}%{_libexecdir}/mitcad/lib/
cp -a squashfs-root/usr/plugins/. %{buildroot}%{_libexecdir}/mitcad/plugins/
cp -a squashfs-root/usr/share/mitcad %{buildroot}%{_libexecdir}/mitcad/share/

# The OpenSSL of the AppImage is newer than the one of the distribution
# and does not follow its crypto policy. None of the libraries of the
# AppImage needs a symbol of it that the OpenSSL 3 of the system does
# not have, so the system's is used instead: the TLS of the application
# then follows the crypto policy of the distribution. The fallback
# configuration of the AppImage (the "openssl.cnf" of its own data) is
# only used when the bundled OpenSSL cannot load the configuration of
# the system, and it is not needed here.
rm -f %{buildroot}%{_libexecdir}/mitcad/lib/libssl.so.3 \
      %{buildroot}%{_libexecdir}/mitcad/lib/libcrypto.so.3 \
      %{buildroot}%{_libexecdir}/mitcad/share/mitcad/openssl.cnf

# The entry points of the package are the binaries of the private
# directory: the application, its command line interface and the
# thumbnailer of the file managers.
ln -s %{_libexecdir}/mitcad/bin/mitcad %{buildroot}%{_bindir}/mitcad
ln -s %{_libexecdir}/mitcad/bin/mitcad-cli %{buildroot}%{_bindir}/mitcad-cli
ln -s %{_libexecdir}/mitcad/bin/mitcad-thumbnailer %{buildroot}%{_bindir}/mitcad-thumbnailer

install -Dm644 squashfs-root/usr/share/applications/mitcad.desktop \
    %{buildroot}%{_datadir}/applications/mitcad.desktop
install -Dm644 squashfs-root/usr/share/mime/packages/mitcad.xml \
    %{buildroot}%{_datadir}/mime/packages/mitcad.xml
install -Dm644 squashfs-root/usr/share/thumbnailers/mitcad.thumbnailer \
    %{buildroot}%{_datadir}/thumbnailers/mitcad.thumbnailer

# The icons of the application are the ones of the AppImage.
for size in 16 24 32 48 64 96 128 256; do
    install -Dm644 squashfs-root/usr/share/icons/hicolor/${size}x${size}/apps/mitcad.png \
        %{buildroot}%{_datadir}/icons/hicolor/${size}x${size}/apps/mitcad.png
done

install -Dm644 squashfs-root/usr/share/doc/mitcad/LICENSE \
    %{buildroot}%{_licensedir}/mitcad/LICENSE
cp -a squashfs-root/usr/share/doc/mitcad/licenses %{buildroot}%{_licensedir}/mitcad/
install -Dm644 squashfs-root/usr/share/doc/mitcad/THIRD-PARTY-NOTICES.txt \
    %{buildroot}%{_docdir}/mitcad/THIRD-PARTY-NOTICES.txt

%post
# Refresh the desktop entry, the MIME database and the icon cache. Every
# helper is optional, so a missing one is simply skipped.
if command -v update-desktop-database >/dev/null 2>&1; then
    update-desktop-database -q %{_datadir}/applications || :
fi
if command -v update-mime-database >/dev/null 2>&1; then
    update-mime-database %{_datadir}/mime || :
fi
if command -v gtk-update-icon-cache >/dev/null 2>&1; then
    gtk-update-icon-cache -q -t -f %{_datadir}/icons/hicolor || :
fi

%postun
if command -v update-desktop-database >/dev/null 2>&1; then
    update-desktop-database -q %{_datadir}/applications || :
fi
if command -v update-mime-database >/dev/null 2>&1; then
    update-mime-database %{_datadir}/mime || :
fi
if command -v gtk-update-icon-cache >/dev/null 2>&1; then
    gtk-update-icon-cache -q -t -f %{_datadir}/icons/hicolor || :
fi

%files
%license %{_licensedir}/mitcad/LICENSE
%license %{_licensedir}/mitcad/licenses
%doc %{_docdir}/mitcad/THIRD-PARTY-NOTICES.txt
%{_bindir}/mitcad
%{_bindir}/mitcad-cli
%{_bindir}/mitcad-thumbnailer
%{_libexecdir}/mitcad/bin
%{_libexecdir}/mitcad/lib
%{_libexecdir}/mitcad/plugins
%{_libexecdir}/mitcad/share
%{_datadir}/applications/mitcad.desktop
%{_datadir}/icons/hicolor/16x16/apps/mitcad.png
%{_datadir}/icons/hicolor/24x24/apps/mitcad.png
%{_datadir}/icons/hicolor/32x32/apps/mitcad.png
%{_datadir}/icons/hicolor/48x48/apps/mitcad.png
%{_datadir}/icons/hicolor/64x64/apps/mitcad.png
%{_datadir}/icons/hicolor/96x96/apps/mitcad.png
%{_datadir}/icons/hicolor/128x128/apps/mitcad.png
%{_datadir}/icons/hicolor/256x256/apps/mitcad.png
%{_datadir}/mime/packages/mitcad.xml
%{_datadir}/thumbnailers/mitcad.thumbnailer

%changelog
* Fri Jan 01 2027 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.100.0-1
- update to 0.100.0

* Wed Dec 30 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.99.0-1
- update to 0.99.0

* Sat Dec 26 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.97.0-1
- update to 0.97.0

* Thu Dec 24 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.96.0-1
- update to 0.96.0

* Mon Dec 21 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.94.0-1
- update to 0.94.0

* Tue Dec 08 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.84.0-1
- update to 0.84.0

* Sun Dec 06 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.83.0-1
- update to 0.83.0

* Fri Dec 04 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.80.0-1
- update to 0.80.0

* Tue Dec 01 2026 Gustavo Bosmak <gustavo.bosmak@gmail.com> - 0.79.0-1
- initial COPR package (built from the upstream AppImage)
- sha256 of the AppImage:
  904566f22f24964fbd2dc1f38d6d8d6ded93ebad462b139c4590d6464db689fc
