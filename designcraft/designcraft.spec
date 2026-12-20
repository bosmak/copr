%global debug_package %{nil}
# Upstream ships prebuilt, already-stripped binaries. Re-running strip on
# them would mutate the ELF section metadata and diverge from upstream's
# released bytes; disabling it keeps the shipped binaries bit-identical.
%global __strip /bin/true

Name:           designcraft
Version:        0.23.0
Release:        1%{?dist}
Summary:        Open-source page layout and publishing app
License:        MIT OR Apache-2.0
URL:            https://github.com/storytold/designcraft
# Upstream publishes a prebuilt RPM for Linux. We rebundle its payload:
# the very same binaries and desktop integration, repacked with Fedora's
# directory layout (licenses under /usr/share/licenses, docs under
# /usr/share/doc) so the app can be installed straight from this project.
Source0:        https://github.com/storytold/designcraft/releases/download/v%{version}/designcraft-%{version}-linux-x86_64.rpm
# Upstream's checksum list, used in the prep section to verify Source0.
Source1:        https://github.com/storytold/designcraft/releases/download/v%{version}/SHA256SUMS.txt

# Upstream's own RPM requires its libraries explicitly, so we do the
# same: the sonames it lists are translated into the Fedora packages
# that provide them. Some of them are loaded with dlopen() at runtime,
# so rpm's automatic ELF dependency detection does not see them.
Requires:       libxkbcommon
Requires:       libxkbcommon-x11
Requires:       (vulkan-loader or mesa-libEGL)

# Upstream only publishes x86_64 Linux builds.
ExclusiveArch:  x86_64

%description
DesignCraft is an open-source page layout and publishing application: lay out magazines, books and print documents with pages, frames, styles and a grid, then export to PDF and other formats.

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
install -Dm755 payload/usr/bin/designcraft %{buildroot}%{_bindir}/designcraft
install -Dm755 payload/usr/bin/designcraft-cli %{buildroot}%{_bindir}/designcraft-cli
install -Dm644 payload/usr/share/applications/ai.storyteller.designcraft.desktop %{buildroot}%{_datadir}/applications/ai.storyteller.designcraft.desktop
install -Dm644 payload/usr/share/bash-completion/completions/designcraft-cli %{buildroot}%{_datadir}/bash-completion/completions/designcraft-cli
install -Dm644 payload/usr/share/doc/designcraft/LICENSE-APACHE %{buildroot}%{_licensedir}/designcraft/LICENSE-APACHE
install -Dm644 payload/usr/share/doc/designcraft/LICENSE-MIT %{buildroot}%{_licensedir}/designcraft/LICENSE-MIT
install -Dm644 payload/usr/share/doc/designcraft/NOTICE %{buildroot}%{_licensedir}/designcraft/NOTICE
install -Dm644 payload/usr/share/doc/designcraft/OFL-biz-ud-mincho.txt %{buildroot}%{_licensedir}/designcraft/OFL-biz-ud-mincho.txt
install -Dm644 payload/usr/share/doc/designcraft/OFL-biz-ud-pgothic.txt %{buildroot}%{_licensedir}/designcraft/OFL-biz-ud-pgothic.txt
install -Dm644 payload/usr/share/doc/designcraft/OFL-lxgw-wenkai-lite.txt %{buildroot}%{_licensedir}/designcraft/OFL-lxgw-wenkai-lite.txt
install -Dm644 payload/usr/share/doc/designcraft/OFL-nanum-gothic.txt %{buildroot}%{_licensedir}/designcraft/OFL-nanum-gothic.txt
install -Dm644 payload/usr/share/doc/designcraft/OFL-noto-sans-arabic.txt %{buildroot}%{_licensedir}/designcraft/OFL-noto-sans-arabic.txt
install -Dm644 payload/usr/share/doc/designcraft/OFL-noto-sans-cjk-sc.txt %{buildroot}%{_licensedir}/designcraft/OFL-noto-sans-cjk-sc.txt
install -Dm644 payload/usr/share/doc/designcraft/OFL-noto-sans-devanagari.txt %{buildroot}%{_licensedir}/designcraft/OFL-noto-sans-devanagari.txt
install -Dm644 payload/usr/share/doc/designcraft/OFL-noto-sans-georgian.txt %{buildroot}%{_licensedir}/designcraft/OFL-noto-sans-georgian.txt
install -Dm644 payload/usr/share/doc/designcraft/OFL-noto-sans-hebrew.txt %{buildroot}%{_licensedir}/designcraft/OFL-noto-sans-hebrew.txt
install -Dm644 payload/usr/share/doc/designcraft/OFL-noto-sans-symbols-2.txt %{buildroot}%{_licensedir}/designcraft/OFL-noto-sans-symbols-2.txt
install -Dm644 payload/usr/share/doc/designcraft/OFL-noto-sans-symbols.txt %{buildroot}%{_licensedir}/designcraft/OFL-noto-sans-symbols.txt
install -Dm644 payload/usr/share/doc/designcraft/OFL-noto-sans-thai.txt %{buildroot}%{_licensedir}/designcraft/OFL-noto-sans-thai.txt
install -Dm644 payload/usr/share/doc/designcraft/OFL-shippori-mincho.txt %{buildroot}%{_licensedir}/designcraft/OFL-shippori-mincho.txt
install -Dm644 payload/usr/share/doc/designcraft/README.md %{buildroot}%{_docdir}/designcraft/README.md
install -Dm644 payload/usr/share/fish/vendor_completions.d/designcraft-cli.fish %{buildroot}%{_datadir}/fish/vendor_completions.d/designcraft-cli.fish
install -Dm644 payload/usr/share/icons/hicolor/128x128/apps/ai.storyteller.designcraft.png %{buildroot}%{_datadir}/icons/hicolor/128x128/apps/ai.storyteller.designcraft.png
install -Dm644 payload/usr/share/icons/hicolor/16x16/apps/ai.storyteller.designcraft.png %{buildroot}%{_datadir}/icons/hicolor/16x16/apps/ai.storyteller.designcraft.png
install -Dm644 payload/usr/share/icons/hicolor/24x24/apps/ai.storyteller.designcraft.png %{buildroot}%{_datadir}/icons/hicolor/24x24/apps/ai.storyteller.designcraft.png
install -Dm644 payload/usr/share/icons/hicolor/256x256/apps/ai.storyteller.designcraft.png %{buildroot}%{_datadir}/icons/hicolor/256x256/apps/ai.storyteller.designcraft.png
install -Dm644 payload/usr/share/icons/hicolor/32x32/apps/ai.storyteller.designcraft.png %{buildroot}%{_datadir}/icons/hicolor/32x32/apps/ai.storyteller.designcraft.png
install -Dm644 payload/usr/share/icons/hicolor/48x48/apps/ai.storyteller.designcraft.png %{buildroot}%{_datadir}/icons/hicolor/48x48/apps/ai.storyteller.designcraft.png
install -Dm644 payload/usr/share/icons/hicolor/512x512/apps/ai.storyteller.designcraft.png %{buildroot}%{_datadir}/icons/hicolor/512x512/apps/ai.storyteller.designcraft.png
install -Dm644 payload/usr/share/icons/hicolor/64x64/apps/ai.storyteller.designcraft.png %{buildroot}%{_datadir}/icons/hicolor/64x64/apps/ai.storyteller.designcraft.png
install -Dm644 payload/usr/share/icons/hicolor/scalable/apps/ai.storyteller.designcraft.svg %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/ai.storyteller.designcraft.svg
install -Dm644 payload/usr/share/man/man1/designcraft-cli-app.1 %{buildroot}%{_mandir}/man1/designcraft-cli-app.1
install -Dm644 payload/usr/share/man/man1/designcraft-cli-bench.1 %{buildroot}%{_mandir}/man1/designcraft-cli-bench.1
install -Dm644 payload/usr/share/man/man1/designcraft-cli-commands.1 %{buildroot}%{_mandir}/man1/designcraft-cli-commands.1
install -Dm644 payload/usr/share/man/man1/designcraft-cli-describe.1 %{buildroot}%{_mandir}/man1/designcraft-cli-describe.1
install -Dm644 payload/usr/share/man/man1/designcraft-cli-links.1 %{buildroot}%{_mandir}/man1/designcraft-cli-links.1
install -Dm644 payload/usr/share/man/man1/designcraft-cli-mcp.1 %{buildroot}%{_mandir}/man1/designcraft-cli-mcp.1
install -Dm644 payload/usr/share/man/man1/designcraft-cli-perf.1 %{buildroot}%{_mandir}/man1/designcraft-cli-perf.1
install -Dm644 payload/usr/share/man/man1/designcraft-cli-run.1 %{buildroot}%{_mandir}/man1/designcraft-cli-run.1
install -Dm644 payload/usr/share/man/man1/designcraft-cli-script.1 %{buildroot}%{_mandir}/man1/designcraft-cli-script.1
install -Dm644 payload/usr/share/man/man1/designcraft-cli-thumbnail.1 %{buildroot}%{_mandir}/man1/designcraft-cli-thumbnail.1
install -Dm644 payload/usr/share/man/man1/designcraft-cli-validate-pdf.1 %{buildroot}%{_mandir}/man1/designcraft-cli-validate-pdf.1
install -Dm644 payload/usr/share/man/man1/designcraft-cli.1 %{buildroot}%{_mandir}/man1/designcraft-cli.1
install -Dm644 payload/usr/share/metainfo/ai.storyteller.designcraft.metainfo.xml %{buildroot}%{_datadir}/metainfo/ai.storyteller.designcraft.metainfo.xml
install -Dm644 payload/usr/share/mime/packages/ai.storyteller.designcraft.xml %{buildroot}%{_datadir}/mime/packages/ai.storyteller.designcraft.xml
install -Dm644 payload/usr/share/zsh/site-functions/_designcraft-cli %{buildroot}%{_datadir}/zsh/site-functions/_designcraft-cli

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
%license %{_licensedir}/designcraft/LICENSE-APACHE
%license %{_licensedir}/designcraft/LICENSE-MIT
%license %{_licensedir}/designcraft/NOTICE
%license %{_licensedir}/designcraft/OFL-*
%doc %{_docdir}/designcraft/README.md
%{_bindir}/designcraft
%{_bindir}/designcraft-cli
%{_datadir}/applications/ai.storyteller.designcraft.desktop
%{_datadir}/bash-completion/completions/designcraft-cli
%{_datadir}/fish/vendor_completions.d/designcraft-cli.fish
%{_datadir}/icons/hicolor/*/apps/ai.storyteller.designcraft.png
%{_datadir}/icons/hicolor/*/apps/ai.storyteller.designcraft.svg
%{_mandir}/man1/designcraft-cli-app.1*
%{_mandir}/man1/designcraft-cli-bench.1*
%{_mandir}/man1/designcraft-cli-commands.1*
%{_mandir}/man1/designcraft-cli-describe.1*
%{_mandir}/man1/designcraft-cli-links.1*
%{_mandir}/man1/designcraft-cli-mcp.1*
%{_mandir}/man1/designcraft-cli-perf.1*
%{_mandir}/man1/designcraft-cli-run.1*
%{_mandir}/man1/designcraft-cli-script.1*
%{_mandir}/man1/designcraft-cli-thumbnail.1*
%{_mandir}/man1/designcraft-cli-validate-pdf.1*
%{_mandir}/man1/designcraft-cli.1*
%{_datadir}/metainfo/ai.storyteller.designcraft.metainfo.xml
%{_datadir}/mime/packages/ai.storyteller.designcraft.xml
%{_datadir}/zsh/site-functions/_designcraft-cli

%changelog
* Sun Dec 20 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.23.0-1
- update to 0.23.0

* Sun Nov 29 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.22.0-1
- update to 0.22.0

* Tue Nov 24 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.21.1-1
- update to 0.21.1

* Thu Nov 12 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.20.1-1
- update to 0.20.1

* Mon Nov 09 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.19.0-1
- update to 0.19.0

* Sat Nov 07 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.18.0-1
- update to 0.18.0

* Thu Nov 05 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.17.2-1
- update to 0.17.2

* Tue Nov 03 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.17.0-1
- update to 0.17.0

* Mon Nov 02 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.16.0-1
- update to 0.16.0

* Sat Oct 31 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.15.2-1
- update to 0.15.2

* Wed Oct 28 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.14.0-1
- update to 0.14.0

* Sun Oct 25 2026 Gustavo Bosmak <gustavo.bosmak@gmail.com> - 0.13.0-1
- update to 0.13.0

* Sun Oct 25 2026 Gustavo Bosmak <gustavo.bosmak@gmail.com> - 0.12.0-1
- initial COPR package (rebundle of the upstream RPM)
