%global debug_package %{nil}
# Upstream ships prebuilt, already-stripped binaries. Re-running strip on
# them would mutate the ELF section metadata and diverge from upstream's
# released bytes; disabling it keeps the shipped binaries bit-identical.
%global __strip /bin/true

Name:           soundcraft
Version:        0.21.0
Release:        1%{?dist}
Summary:        Open-source digital audio workstation: record, edit and mix
License:        MIT OR Apache-2.0
URL:            https://github.com/storytold/soundcraft
# Upstream publishes a prebuilt RPM for Linux. We rebundle its payload:
# the very same binaries and desktop integration, repacked with Fedora's
# directory layout (licenses under /usr/share/licenses, docs under
# /usr/share/doc) so the app can be installed straight from this project.
Source0:        https://github.com/storytold/soundcraft/releases/download/v%{version}/soundcraft-%{version}-linux-x86_64.rpm
# Upstream's checksum list, used in the prep section to verify Source0.
Source1:        https://github.com/storytold/soundcraft/releases/download/v%{version}/SHA256SUMS.txt

# Upstream's own RPM requires its libraries explicitly, so we do the
# same: the sonames it lists are translated into the Fedora packages
# that provide them. Some of them are loaded with dlopen() at runtime,
# so rpm's automatic ELF dependency detection does not see them.
Requires:       alsa-lib
Requires:       libxkbcommon
Requires:       (vulkan-loader or mesa-libEGL)

# Upstream only publishes x86_64 Linux builds.
ExclusiveArch:  x86_64

%description
SoundCraft is an open-source, native digital audio workstation. Record, edit and mix multitrack audio and MIDI in Edit and Mix windows that work the way studio engineers expect.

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
install -Dm755 payload/usr/bin/soundcraft %{buildroot}%{_bindir}/soundcraft
install -Dm755 payload/usr/bin/soundcraft-cli %{buildroot}%{_bindir}/soundcraft-cli
install -Dm644 payload/usr/share/applications/ai.storyteller.soundcraft.desktop %{buildroot}%{_datadir}/applications/ai.storyteller.soundcraft.desktop
install -Dm644 payload/usr/share/bash-completion/completions/soundcraft-cli %{buildroot}%{_datadir}/bash-completion/completions/soundcraft-cli
install -Dm644 payload/usr/share/doc/soundcraft/ATTRIBUTION.md %{buildroot}%{_docdir}/soundcraft/ATTRIBUTION.md
install -Dm644 payload/usr/share/doc/soundcraft/LICENSE-APACHE %{buildroot}%{_licensedir}/soundcraft/LICENSE-APACHE
install -Dm644 payload/usr/share/doc/soundcraft/LICENSE-MIT %{buildroot}%{_licensedir}/soundcraft/LICENSE-MIT
install -Dm644 payload/usr/share/doc/soundcraft/NOTICE %{buildroot}%{_licensedir}/soundcraft/NOTICE
install -Dm644 payload/usr/share/doc/soundcraft/README.md %{buildroot}%{_docdir}/soundcraft/README.md
install -Dm644 payload/usr/share/fish/vendor_completions.d/soundcraft-cli.fish %{buildroot}%{_datadir}/fish/vendor_completions.d/soundcraft-cli.fish
install -Dm644 payload/usr/share/icons/hicolor/128x128/apps/ai.storyteller.soundcraft.png %{buildroot}%{_datadir}/icons/hicolor/128x128/apps/ai.storyteller.soundcraft.png
install -Dm644 payload/usr/share/icons/hicolor/16x16/apps/ai.storyteller.soundcraft.png %{buildroot}%{_datadir}/icons/hicolor/16x16/apps/ai.storyteller.soundcraft.png
install -Dm644 payload/usr/share/icons/hicolor/24x24/apps/ai.storyteller.soundcraft.png %{buildroot}%{_datadir}/icons/hicolor/24x24/apps/ai.storyteller.soundcraft.png
install -Dm644 payload/usr/share/icons/hicolor/256x256/apps/ai.storyteller.soundcraft.png %{buildroot}%{_datadir}/icons/hicolor/256x256/apps/ai.storyteller.soundcraft.png
install -Dm644 payload/usr/share/icons/hicolor/32x32/apps/ai.storyteller.soundcraft.png %{buildroot}%{_datadir}/icons/hicolor/32x32/apps/ai.storyteller.soundcraft.png
install -Dm644 payload/usr/share/icons/hicolor/48x48/apps/ai.storyteller.soundcraft.png %{buildroot}%{_datadir}/icons/hicolor/48x48/apps/ai.storyteller.soundcraft.png
install -Dm644 payload/usr/share/icons/hicolor/512x512/apps/ai.storyteller.soundcraft.png %{buildroot}%{_datadir}/icons/hicolor/512x512/apps/ai.storyteller.soundcraft.png
install -Dm644 payload/usr/share/icons/hicolor/64x64/apps/ai.storyteller.soundcraft.png %{buildroot}%{_datadir}/icons/hicolor/64x64/apps/ai.storyteller.soundcraft.png
install -Dm644 payload/usr/share/icons/hicolor/scalable/apps/ai.storyteller.soundcraft.svg %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/ai.storyteller.soundcraft.svg
install -Dm644 payload/usr/share/man/man1/soundcraft-cli-app.1 %{buildroot}%{_mandir}/man1/soundcraft-cli-app.1
install -Dm644 payload/usr/share/man/man1/soundcraft-cli-commands.1 %{buildroot}%{_mandir}/man1/soundcraft-cli-commands.1
install -Dm644 payload/usr/share/man/man1/soundcraft-cli-convert.1 %{buildroot}%{_mandir}/man1/soundcraft-cli-convert.1
install -Dm644 payload/usr/share/man/man1/soundcraft-cli-describe.1 %{buildroot}%{_mandir}/man1/soundcraft-cli-describe.1
install -Dm644 payload/usr/share/man/man1/soundcraft-cli-info.1 %{buildroot}%{_mandir}/man1/soundcraft-cli-info.1
install -Dm644 payload/usr/share/man/man1/soundcraft-cli-mcp.1 %{buildroot}%{_mandir}/man1/soundcraft-cli-mcp.1
install -Dm644 payload/usr/share/man/man1/soundcraft-cli-parity.1 %{buildroot}%{_mandir}/man1/soundcraft-cli-parity.1
install -Dm644 payload/usr/share/man/man1/soundcraft-cli-plugins.1 %{buildroot}%{_mandir}/man1/soundcraft-cli-plugins.1
install -Dm644 payload/usr/share/man/man1/soundcraft-cli-run.1 %{buildroot}%{_mandir}/man1/soundcraft-cli-run.1
install -Dm644 payload/usr/share/man/man1/soundcraft-cli-script.1 %{buildroot}%{_mandir}/man1/soundcraft-cli-script.1
install -Dm644 payload/usr/share/man/man1/soundcraft-cli.1 %{buildroot}%{_mandir}/man1/soundcraft-cli.1
install -Dm644 payload/usr/share/metainfo/ai.storyteller.soundcraft.metainfo.xml %{buildroot}%{_datadir}/metainfo/ai.storyteller.soundcraft.metainfo.xml
install -Dm644 payload/usr/share/mime/packages/ai.storyteller.soundcraft.xml %{buildroot}%{_datadir}/mime/packages/ai.storyteller.soundcraft.xml
install -Dm644 payload/usr/share/zsh/site-functions/_soundcraft-cli %{buildroot}%{_datadir}/zsh/site-functions/_soundcraft-cli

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
%license %{_licensedir}/soundcraft/LICENSE-APACHE
%license %{_licensedir}/soundcraft/LICENSE-MIT
%license %{_licensedir}/soundcraft/NOTICE
%doc %{_docdir}/soundcraft/ATTRIBUTION.md
%doc %{_docdir}/soundcraft/README.md
%{_bindir}/soundcraft
%{_bindir}/soundcraft-cli
%{_datadir}/applications/ai.storyteller.soundcraft.desktop
%{_datadir}/bash-completion/completions/soundcraft-cli
%{_datadir}/fish/vendor_completions.d/soundcraft-cli.fish
%{_datadir}/icons/hicolor/*/apps/ai.storyteller.soundcraft.png
%{_datadir}/icons/hicolor/*/apps/ai.storyteller.soundcraft.svg
%{_mandir}/man1/soundcraft-cli-app.1*
%{_mandir}/man1/soundcraft-cli-commands.1*
%{_mandir}/man1/soundcraft-cli-convert.1*
%{_mandir}/man1/soundcraft-cli-describe.1*
%{_mandir}/man1/soundcraft-cli-info.1*
%{_mandir}/man1/soundcraft-cli-mcp.1*
%{_mandir}/man1/soundcraft-cli-parity.1*
%{_mandir}/man1/soundcraft-cli-plugins.1*
%{_mandir}/man1/soundcraft-cli-run.1*
%{_mandir}/man1/soundcraft-cli-script.1*
%{_mandir}/man1/soundcraft-cli.1*
%{_datadir}/metainfo/ai.storyteller.soundcraft.metainfo.xml
%{_datadir}/mime/packages/ai.storyteller.soundcraft.xml
%{_datadir}/zsh/site-functions/_soundcraft-cli

%changelog
* Sun Nov 29 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.21.0-1
- update to 0.21.0

* Thu Nov 12 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.20.1-1
- update to 0.20.1

* Mon Nov 09 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.19.0-1
- update to 0.19.0

* Sat Nov 07 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.18.0-1
- update to 0.18.0

* Thu Nov 05 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.17.1-1
- update to 0.17.1

* Tue Nov 03 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.17.0-1
- update to 0.17.0

* Mon Nov 02 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.16.0-1
- update to 0.16.0

* Sat Oct 31 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.15.0-1
- update to 0.15.0

* Wed Oct 28 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.14.0-1
- update to 0.14.0

* Sun Oct 25 2026 Gustavo Bosmak <gustavo.bosmak@gmail.com> - 0.13.1-1
- update to 0.13.1

* Sun Oct 25 2026 Gustavo Bosmak <gustavo.bosmak@gmail.com> - 0.12.1-1
- initial COPR package (rebundle of the upstream RPM)
