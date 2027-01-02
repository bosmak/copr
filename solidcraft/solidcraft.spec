%global debug_package %{nil}
# Upstream ships prebuilt, already-stripped binaries. Re-running strip on
# them would mutate the ELF section metadata and diverge from upstream's
# released bytes; disabling it keeps the shipped binaries bit-identical.
%global __strip /bin/true

Name:           solidcraft
Version:        0.80.0
Release:        1%{?dist}
Summary:        Open-source parametric 3D CAD application
License:        MIT OR Apache-2.0
URL:            https://solidcraft.io
# Upstream publishes a prebuilt RPM for Linux. We rebundle its payload:
# the very same binaries and desktop integration, repacked with Fedora's
# directory layout (licenses under /usr/share/licenses, docs under
# /usr/share/doc) so the app can be installed straight from this project.
Source0:        https://github.com/tangency-labs/solidcraft/releases/download/v%{version}/solidcraft-%{version}-linux-x86_64.rpm
# Upstream's checksum list, used in the prep section to verify Source0.
Source1:        https://github.com/tangency-labs/solidcraft/releases/download/v%{version}/SHA256SUMS.txt

# Upstream's own RPM requires its libraries explicitly, so we do the
# same: the sonames it lists are translated into the Fedora packages
# that provide them. Some of them are loaded with dlopen() at runtime,
# so rpm's automatic ELF dependency detection does not see them.
Requires:       libxkbcommon
Requires:       libxkbcommon-x11
Requires:       libwayland-client
Requires:       libX11
Requires:       libX11-xcb
Requires:       libxcb
Requires:       libXcursor
Requires:       libXi
Requires:       (vulkan-loader or mesa-libEGL)
# update-mime-database is used by the post-install scriptlet.
Requires(post): shared-mime-info
# The GPU drivers the renderer talks to; not needed to install the app.
Recommends:     mesa-vulkan-drivers
Recommends:     mesa-dri-drivers

# Upstream only publishes x86_64 Linux builds.
ExclusiveArch:  x86_64

%description
SolidCraft is an open-source parametric 3D CAD application written in Rust.
Sketch on a plane, constrain and dimension the sketch, turn profiles into
solids on a feature timeline, and change a parameter to watch the timeline
rebuild.

The package ships the desktop application (solidcraft), the headless command
line interface (solidcraft-cli) and its legacy alias (solvecraft-cli), plus
the desktop entry, the AppStream metadata and the .solidcraft MIME type.

This is a rebundle of the RPM published by upstream: the binaries are the
very same ones upstream ships.

%prep
# Verify the downloaded RPM against upstream's checksum list.
rpm_file=%{SOURCE0}
base=$(basename "$rpm_file")
expected=$(awk -v f="$base" '$2 == f { print $1 }' %{SOURCE1})
if [ -z "$expected" ]; then
    echo "No checksum for $base in %{SOURCE1}" >&2
    exit 1
fi
actual=$(sha256sum "$rpm_file" | awk '{ print $1 }')
if [ "$expected" != "$actual" ]; then
    echo "SHA256 mismatch for $base: expected $expected, got $actual" >&2
    exit 1
fi

# Unpack the upstream RPM payload. rpm2archive turns the RPM into a tar of
# its files, so we need neither cpio nor bsdtar to read it.
mkdir -p payload
rpm2archive -n %{SOURCE0} | tar -xf - -C payload

%build
# Nothing to build — we ship upstream's prebuilt binaries verbatim.

%install
install -Dm755 payload/usr/bin/solidcraft %{buildroot}%{_bindir}/solidcraft
install -Dm755 payload/usr/bin/solidcraft-cli %{buildroot}%{_bindir}/solidcraft-cli
install -Dm644 payload/usr/share/applications/io.tangencylabs.solidcraft.desktop %{buildroot}%{_datadir}/applications/io.tangencylabs.solidcraft.desktop
install -Dm644 payload/usr/share/applications/io.tangencylabs.solidcraft.workshop-links.desktop %{buildroot}%{_datadir}/applications/io.tangencylabs.solidcraft.workshop-links.desktop
install -Dm644 payload/usr/share/doc/solidcraft/LICENSE-APACHE %{buildroot}%{_licensedir}/solidcraft/LICENSE-APACHE
install -Dm644 payload/usr/share/doc/solidcraft/LICENSE-MIT %{buildroot}%{_licensedir}/solidcraft/LICENSE-MIT
install -Dm644 payload/usr/share/doc/solidcraft/NOTICE %{buildroot}%{_licensedir}/solidcraft/NOTICE
install -Dm644 payload/usr/share/doc/solidcraft/README.md %{buildroot}%{_docdir}/solidcraft/README.md
install -Dm644 payload/usr/share/doc/solidcraft/THIRD-PARTY-LICENSES.txt %{buildroot}%{_docdir}/solidcraft/THIRD-PARTY-LICENSES.txt
install -Dm644 payload/usr/share/icons/hicolor/128x128/apps/io.tangencylabs.solidcraft.png %{buildroot}%{_datadir}/icons/hicolor/128x128/apps/io.tangencylabs.solidcraft.png
install -Dm644 payload/usr/share/icons/hicolor/128x128/mimetypes/io.tangencylabs.solidcraft.assembly.png %{buildroot}%{_datadir}/icons/hicolor/128x128/mimetypes/io.tangencylabs.solidcraft.assembly.png
install -Dm644 payload/usr/share/icons/hicolor/128x128/mimetypes/io.tangencylabs.solidcraft.drawing-template.png %{buildroot}%{_datadir}/icons/hicolor/128x128/mimetypes/io.tangencylabs.solidcraft.drawing-template.png
install -Dm644 payload/usr/share/icons/hicolor/128x128/mimetypes/io.tangencylabs.solidcraft.drawing.png %{buildroot}%{_datadir}/icons/hicolor/128x128/mimetypes/io.tangencylabs.solidcraft.drawing.png
install -Dm644 payload/usr/share/icons/hicolor/128x128/mimetypes/io.tangencylabs.solidcraft.part.png %{buildroot}%{_datadir}/icons/hicolor/128x128/mimetypes/io.tangencylabs.solidcraft.part.png
install -Dm644 payload/usr/share/icons/hicolor/16x16/apps/io.tangencylabs.solidcraft.png %{buildroot}%{_datadir}/icons/hicolor/16x16/apps/io.tangencylabs.solidcraft.png
install -Dm644 payload/usr/share/icons/hicolor/16x16/mimetypes/io.tangencylabs.solidcraft.assembly.png %{buildroot}%{_datadir}/icons/hicolor/16x16/mimetypes/io.tangencylabs.solidcraft.assembly.png
install -Dm644 payload/usr/share/icons/hicolor/16x16/mimetypes/io.tangencylabs.solidcraft.drawing-template.png %{buildroot}%{_datadir}/icons/hicolor/16x16/mimetypes/io.tangencylabs.solidcraft.drawing-template.png
install -Dm644 payload/usr/share/icons/hicolor/16x16/mimetypes/io.tangencylabs.solidcraft.drawing.png %{buildroot}%{_datadir}/icons/hicolor/16x16/mimetypes/io.tangencylabs.solidcraft.drawing.png
install -Dm644 payload/usr/share/icons/hicolor/16x16/mimetypes/io.tangencylabs.solidcraft.part.png %{buildroot}%{_datadir}/icons/hicolor/16x16/mimetypes/io.tangencylabs.solidcraft.part.png
install -Dm644 payload/usr/share/icons/hicolor/24x24/apps/io.tangencylabs.solidcraft.png %{buildroot}%{_datadir}/icons/hicolor/24x24/apps/io.tangencylabs.solidcraft.png
install -Dm644 payload/usr/share/icons/hicolor/24x24/mimetypes/io.tangencylabs.solidcraft.assembly.png %{buildroot}%{_datadir}/icons/hicolor/24x24/mimetypes/io.tangencylabs.solidcraft.assembly.png
install -Dm644 payload/usr/share/icons/hicolor/24x24/mimetypes/io.tangencylabs.solidcraft.drawing-template.png %{buildroot}%{_datadir}/icons/hicolor/24x24/mimetypes/io.tangencylabs.solidcraft.drawing-template.png
install -Dm644 payload/usr/share/icons/hicolor/24x24/mimetypes/io.tangencylabs.solidcraft.drawing.png %{buildroot}%{_datadir}/icons/hicolor/24x24/mimetypes/io.tangencylabs.solidcraft.drawing.png
install -Dm644 payload/usr/share/icons/hicolor/24x24/mimetypes/io.tangencylabs.solidcraft.part.png %{buildroot}%{_datadir}/icons/hicolor/24x24/mimetypes/io.tangencylabs.solidcraft.part.png
install -Dm644 payload/usr/share/icons/hicolor/256x256/apps/io.tangencylabs.solidcraft.png %{buildroot}%{_datadir}/icons/hicolor/256x256/apps/io.tangencylabs.solidcraft.png
install -Dm644 payload/usr/share/icons/hicolor/256x256/mimetypes/io.tangencylabs.solidcraft.assembly.png %{buildroot}%{_datadir}/icons/hicolor/256x256/mimetypes/io.tangencylabs.solidcraft.assembly.png
install -Dm644 payload/usr/share/icons/hicolor/256x256/mimetypes/io.tangencylabs.solidcraft.drawing-template.png %{buildroot}%{_datadir}/icons/hicolor/256x256/mimetypes/io.tangencylabs.solidcraft.drawing-template.png
install -Dm644 payload/usr/share/icons/hicolor/256x256/mimetypes/io.tangencylabs.solidcraft.drawing.png %{buildroot}%{_datadir}/icons/hicolor/256x256/mimetypes/io.tangencylabs.solidcraft.drawing.png
install -Dm644 payload/usr/share/icons/hicolor/256x256/mimetypes/io.tangencylabs.solidcraft.part.png %{buildroot}%{_datadir}/icons/hicolor/256x256/mimetypes/io.tangencylabs.solidcraft.part.png
install -Dm644 payload/usr/share/icons/hicolor/32x32/apps/io.tangencylabs.solidcraft.png %{buildroot}%{_datadir}/icons/hicolor/32x32/apps/io.tangencylabs.solidcraft.png
install -Dm644 payload/usr/share/icons/hicolor/32x32/mimetypes/io.tangencylabs.solidcraft.assembly.png %{buildroot}%{_datadir}/icons/hicolor/32x32/mimetypes/io.tangencylabs.solidcraft.assembly.png
install -Dm644 payload/usr/share/icons/hicolor/32x32/mimetypes/io.tangencylabs.solidcraft.drawing-template.png %{buildroot}%{_datadir}/icons/hicolor/32x32/mimetypes/io.tangencylabs.solidcraft.drawing-template.png
install -Dm644 payload/usr/share/icons/hicolor/32x32/mimetypes/io.tangencylabs.solidcraft.drawing.png %{buildroot}%{_datadir}/icons/hicolor/32x32/mimetypes/io.tangencylabs.solidcraft.drawing.png
install -Dm644 payload/usr/share/icons/hicolor/32x32/mimetypes/io.tangencylabs.solidcraft.part.png %{buildroot}%{_datadir}/icons/hicolor/32x32/mimetypes/io.tangencylabs.solidcraft.part.png
install -Dm644 payload/usr/share/icons/hicolor/48x48/apps/io.tangencylabs.solidcraft.png %{buildroot}%{_datadir}/icons/hicolor/48x48/apps/io.tangencylabs.solidcraft.png
install -Dm644 payload/usr/share/icons/hicolor/48x48/mimetypes/io.tangencylabs.solidcraft.assembly.png %{buildroot}%{_datadir}/icons/hicolor/48x48/mimetypes/io.tangencylabs.solidcraft.assembly.png
install -Dm644 payload/usr/share/icons/hicolor/48x48/mimetypes/io.tangencylabs.solidcraft.drawing-template.png %{buildroot}%{_datadir}/icons/hicolor/48x48/mimetypes/io.tangencylabs.solidcraft.drawing-template.png
install -Dm644 payload/usr/share/icons/hicolor/48x48/mimetypes/io.tangencylabs.solidcraft.drawing.png %{buildroot}%{_datadir}/icons/hicolor/48x48/mimetypes/io.tangencylabs.solidcraft.drawing.png
install -Dm644 payload/usr/share/icons/hicolor/48x48/mimetypes/io.tangencylabs.solidcraft.part.png %{buildroot}%{_datadir}/icons/hicolor/48x48/mimetypes/io.tangencylabs.solidcraft.part.png
install -Dm644 payload/usr/share/icons/hicolor/512x512/apps/io.tangencylabs.solidcraft.png %{buildroot}%{_datadir}/icons/hicolor/512x512/apps/io.tangencylabs.solidcraft.png
install -Dm644 payload/usr/share/icons/hicolor/512x512/mimetypes/io.tangencylabs.solidcraft.assembly.png %{buildroot}%{_datadir}/icons/hicolor/512x512/mimetypes/io.tangencylabs.solidcraft.assembly.png
install -Dm644 payload/usr/share/icons/hicolor/512x512/mimetypes/io.tangencylabs.solidcraft.drawing-template.png %{buildroot}%{_datadir}/icons/hicolor/512x512/mimetypes/io.tangencylabs.solidcraft.drawing-template.png
install -Dm644 payload/usr/share/icons/hicolor/512x512/mimetypes/io.tangencylabs.solidcraft.drawing.png %{buildroot}%{_datadir}/icons/hicolor/512x512/mimetypes/io.tangencylabs.solidcraft.drawing.png
install -Dm644 payload/usr/share/icons/hicolor/512x512/mimetypes/io.tangencylabs.solidcraft.part.png %{buildroot}%{_datadir}/icons/hicolor/512x512/mimetypes/io.tangencylabs.solidcraft.part.png
install -Dm644 payload/usr/share/icons/hicolor/64x64/apps/io.tangencylabs.solidcraft.png %{buildroot}%{_datadir}/icons/hicolor/64x64/apps/io.tangencylabs.solidcraft.png
install -Dm644 payload/usr/share/icons/hicolor/64x64/mimetypes/io.tangencylabs.solidcraft.assembly.png %{buildroot}%{_datadir}/icons/hicolor/64x64/mimetypes/io.tangencylabs.solidcraft.assembly.png
install -Dm644 payload/usr/share/icons/hicolor/64x64/mimetypes/io.tangencylabs.solidcraft.drawing-template.png %{buildroot}%{_datadir}/icons/hicolor/64x64/mimetypes/io.tangencylabs.solidcraft.drawing-template.png
install -Dm644 payload/usr/share/icons/hicolor/64x64/mimetypes/io.tangencylabs.solidcraft.drawing.png %{buildroot}%{_datadir}/icons/hicolor/64x64/mimetypes/io.tangencylabs.solidcraft.drawing.png
install -Dm644 payload/usr/share/icons/hicolor/64x64/mimetypes/io.tangencylabs.solidcraft.part.png %{buildroot}%{_datadir}/icons/hicolor/64x64/mimetypes/io.tangencylabs.solidcraft.part.png
install -Dm644 payload/usr/share/metainfo/io.tangencylabs.solidcraft.metainfo.xml %{buildroot}%{_datadir}/metainfo/io.tangencylabs.solidcraft.metainfo.xml
install -Dm644 payload/usr/share/mime/packages/io.tangencylabs.solidcraft.xml %{buildroot}%{_datadir}/mime/packages/io.tangencylabs.solidcraft.xml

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
%license %{_licensedir}/solidcraft/LICENSE-APACHE
%license %{_licensedir}/solidcraft/LICENSE-MIT
%license %{_licensedir}/solidcraft/NOTICE
%doc %{_docdir}/solidcraft/README.md
%doc %{_docdir}/solidcraft/THIRD-PARTY-LICENSES.txt
%{_bindir}/solidcraft
%{_bindir}/solidcraft-cli
%{_datadir}/applications/io.tangencylabs.solidcraft.desktop
%{_datadir}/applications/io.tangencylabs.solidcraft.workshop-links.desktop
%{_datadir}/icons/hicolor/*/apps/io.tangencylabs.solidcraft.png
%{_datadir}/icons/hicolor/*/apps/io.tangencylabs.solidcraft.assembly.png
%{_datadir}/icons/hicolor/*/apps/io.tangencylabs.solidcraft.drawing-template.png
%{_datadir}/icons/hicolor/*/apps/io.tangencylabs.solidcraft.drawing.png
%{_datadir}/icons/hicolor/*/apps/io.tangencylabs.solidcraft.part.png
%{_datadir}/metainfo/io.tangencylabs.solidcraft.metainfo.xml
%{_datadir}/mime/packages/io.tangencylabs.solidcraft.xml

%changelog
* Sat Jan 02 2027 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.80.0-1
- update to 0.80.0

* Thu Dec 31 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.78.0-1
- update to 0.78.0

* Tue Dec 29 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.77.0-1
- update to 0.77.0

* Sun Dec 27 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.74.0-1
- update to 0.74.0

* Sat Dec 26 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.73.0-1
- update to 0.73.0

* Fri Dec 25 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.72.0-1
- update to 0.72.0

* Thu Dec 24 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.71.0-1
- update to 0.71.0

* Sat Dec 19 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.68.0-1
- update to 0.68.0

* Tue Dec 08 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.58.0-1
- update to 0.58.0

* Mon Dec 07 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.57.0-1
- update to 0.57.0

* Thu Dec 03 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.54.1-1
- update to 0.54.1

* Sun Nov 29 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.52.0-1
- update to 0.52.0

* Sat Nov 28 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.51.2-1
- update to 0.51.2

* Thu Nov 26 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.50.0-1
- update to 0.50.0

* Mon Nov 23 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.47.0-1
- update to 0.47.0

* Sun Nov 22 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.46.2-1
- update to 0.46.2

* Fri Nov 20 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.45.0-1
- update to 0.45.0

* Wed Nov 18 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.44.1-1
- update to 0.44.1

* Tue Nov 17 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.44.0-1
- update to 0.44.0

* Mon Nov 16 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.43.0-1
- update to 0.43.0

* Sat Nov 14 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.42.0-1
- update to 0.42.0

* Fri Nov 13 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.41.0-1
- update to 0.41.0

* Thu Nov 12 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.40.1-1
- update to 0.40.1

* Tue Nov 03 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.30.1-1
- update to 0.30.1

* Sun Nov 01 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.29.0-1
- update to 0.29.0

* Sat Oct 31 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.28.0-1
- update to 0.28.0

* Fri Oct 30 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.27.1-1
- update to 0.27.1

* Thu Oct 29 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.26.1-1
- update to 0.26.1

* Wed Oct 28 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.25.1-1
- update to 0.25.1

* Tue Oct 27 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.24.0-1
- update to 0.24.0

* Mon Oct 26 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.23.1-1
- update to 0.23.1

* Sun Oct 25 2026 Gustavo Bosmak <gustavo.bosmak@gmail.com> - 0.22.1-1
- update to 0.22.1

* Sat Oct 24 2026 Gustavo Bosmak <gustavo.bosmak@gmail.com> - 0.22.0-1
- initial COPR package (rebundle of the upstream RPM)
