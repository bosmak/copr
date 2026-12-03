%global debug_package %{nil}
# Upstream ships prebuilt, already-stripped binaries. Re-running strip on
# them would mutate the ELF section metadata and diverge from upstream's
# released bytes; disabling it keeps the shipped binaries bit-identical.
%global __strip /bin/true

Name:           pdfcraft
Version:        0.23.2
Release:        1%{?dist}
Summary:        Open-source PDF workbench: read, comment, fill and sign
License:        MIT OR Apache-2.0
URL:            https://github.com/storytold/pdfcraft
# Upstream publishes a prebuilt RPM for Linux. We rebundle its payload:
# the very same binaries and desktop integration, repacked with Fedora's
# directory layout (licenses under /usr/share/licenses, docs under
# /usr/share/doc) so the app can be installed straight from this project.
Source0:        https://github.com/storytold/pdfcraft/releases/download/v%{version}/pdfcraft-%{version}-linux-x86_64.rpm
# Upstream's checksum list, used in the prep section to verify Source0.
Source1:        https://github.com/storytold/pdfcraft/releases/download/v%{version}/SHA256SUMS.txt

# Upstream's own RPM requires its libraries explicitly, so we do the
# same: the sonames it lists are translated into the Fedora packages
# that provide them. Some of them are loaded with dlopen() at runtime,
# so rpm's automatic ELF dependency detection does not see them.
Requires:       libxkbcommon
Requires:       (vulkan-loader or mesa-libEGL)

# Upstream only publishes x86_64 Linux builds.
ExclusiveArch:  x86_64

%description
PdfCraft is an open-source PDF workbench. Read, comment on, fill in and sign PDFs; organize, combine and split pages; edit, redact, protect and export documents.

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
install -Dm755 payload/usr/bin/pdfcraft %{buildroot}%{_bindir}/pdfcraft
install -Dm755 payload/usr/bin/pdfcraft-cli %{buildroot}%{_bindir}/pdfcraft-cli
install -Dm644 payload/usr/share/applications/ai.storyteller.pdfcraft.desktop %{buildroot}%{_datadir}/applications/ai.storyteller.pdfcraft.desktop
install -Dm644 payload/usr/share/doc/pdfcraft/ATTRIBUTION.md %{buildroot}%{_docdir}/pdfcraft/ATTRIBUTION.md
install -Dm644 payload/usr/share/doc/pdfcraft/LICENSE-APACHE %{buildroot}%{_licensedir}/pdfcraft/LICENSE-APACHE
install -Dm644 payload/usr/share/doc/pdfcraft/LICENSE-MIT %{buildroot}%{_licensedir}/pdfcraft/LICENSE-MIT
install -Dm644 payload/usr/share/doc/pdfcraft/NOTICE %{buildroot}%{_licensedir}/pdfcraft/NOTICE
install -Dm644 payload/usr/share/doc/pdfcraft/OFL-biz-ud-mincho.txt %{buildroot}%{_licensedir}/pdfcraft/OFL-biz-ud-mincho.txt
install -Dm644 payload/usr/share/doc/pdfcraft/OFL-biz-ud-pgothic.txt %{buildroot}%{_licensedir}/pdfcraft/OFL-biz-ud-pgothic.txt
install -Dm644 payload/usr/share/doc/pdfcraft/OFL-lxgw-wenkai-lite.txt %{buildroot}%{_licensedir}/pdfcraft/OFL-lxgw-wenkai-lite.txt
install -Dm644 payload/usr/share/doc/pdfcraft/OFL-nanum-gothic.txt %{buildroot}%{_licensedir}/pdfcraft/OFL-nanum-gothic.txt
install -Dm644 payload/usr/share/doc/pdfcraft/OFL-noto-sans-arabic.txt %{buildroot}%{_licensedir}/pdfcraft/OFL-noto-sans-arabic.txt
install -Dm644 payload/usr/share/doc/pdfcraft/OFL-noto-sans-cjk-sc.txt %{buildroot}%{_licensedir}/pdfcraft/OFL-noto-sans-cjk-sc.txt
install -Dm644 payload/usr/share/doc/pdfcraft/OFL-noto-sans-devanagari.txt %{buildroot}%{_licensedir}/pdfcraft/OFL-noto-sans-devanagari.txt
install -Dm644 payload/usr/share/doc/pdfcraft/OFL-noto-sans-georgian.txt %{buildroot}%{_licensedir}/pdfcraft/OFL-noto-sans-georgian.txt
install -Dm644 payload/usr/share/doc/pdfcraft/OFL-noto-sans-hebrew.txt %{buildroot}%{_licensedir}/pdfcraft/OFL-noto-sans-hebrew.txt
install -Dm644 payload/usr/share/doc/pdfcraft/OFL-noto-sans-symbols-2.txt %{buildroot}%{_licensedir}/pdfcraft/OFL-noto-sans-symbols-2.txt
install -Dm644 payload/usr/share/doc/pdfcraft/OFL-noto-sans-symbols.txt %{buildroot}%{_licensedir}/pdfcraft/OFL-noto-sans-symbols.txt
install -Dm644 payload/usr/share/doc/pdfcraft/OFL-noto-sans-thai.txt %{buildroot}%{_licensedir}/pdfcraft/OFL-noto-sans-thai.txt
install -Dm644 payload/usr/share/doc/pdfcraft/OFL-shippori-mincho.txt %{buildroot}%{_licensedir}/pdfcraft/OFL-shippori-mincho.txt
install -Dm644 payload/usr/share/doc/pdfcraft/README.md %{buildroot}%{_docdir}/pdfcraft/README.md
install -Dm644 payload/usr/share/doc/pdfcraft/licenses/CMap-LICENSE.txt %{buildroot}%{_licensedir}/pdfcraft/licenses/CMap-LICENSE.txt
install -Dm644 payload/usr/share/doc/pdfcraft/licenses/ICU4X-LICENSE.txt %{buildroot}%{_licensedir}/pdfcraft/licenses/ICU4X-LICENSE.txt
install -Dm644 payload/usr/share/doc/pdfcraft/licenses/egui-Hack-Regular.txt %{buildroot}%{_licensedir}/pdfcraft/licenses/egui-Hack-Regular.txt
install -Dm644 payload/usr/share/doc/pdfcraft/licenses/egui-OFL.txt %{buildroot}%{_licensedir}/pdfcraft/licenses/egui-OFL.txt
install -Dm644 payload/usr/share/doc/pdfcraft/licenses/egui-UFL.txt %{buildroot}%{_licensedir}/pdfcraft/licenses/egui-UFL.txt
install -Dm644 payload/usr/share/doc/pdfcraft/licenses/egui-emoji-icon-font-mit-license.txt %{buildroot}%{_licensedir}/pdfcraft/licenses/egui-emoji-icon-font-mit-license.txt
install -Dm644 payload/usr/share/doc/pdfcraft/licenses/pdf-backend/hayro-cmap/LICENSE-APACHE %{buildroot}%{_licensedir}/pdfcraft/licenses/pdf-backend/hayro-cmap/LICENSE-APACHE
install -Dm644 payload/usr/share/doc/pdfcraft/licenses/pdf-backend/hayro-cmap/LICENSE-MIT %{buildroot}%{_licensedir}/pdfcraft/licenses/pdf-backend/hayro-cmap/LICENSE-MIT
install -Dm644 payload/usr/share/doc/pdfcraft/licenses/pdf-backend/hayro-cmap/LICENSE.txt %{buildroot}%{_licensedir}/pdfcraft/licenses/pdf-backend/hayro-cmap/LICENSE.txt
install -Dm644 payload/usr/share/doc/pdfcraft/licenses/pdf-backend/hayro-interpret/LICENSE-APACHE %{buildroot}%{_licensedir}/pdfcraft/licenses/pdf-backend/hayro-interpret/LICENSE-APACHE
install -Dm644 payload/usr/share/doc/pdfcraft/licenses/pdf-backend/hayro-interpret/LICENSE-MIT %{buildroot}%{_licensedir}/pdfcraft/licenses/pdf-backend/hayro-interpret/LICENSE-MIT
install -Dm644 payload/usr/share/doc/pdfcraft/licenses/pdf-backend/hayro-interpret/assets/CGATS_LICENSE.txt %{buildroot}%{_licensedir}/pdfcraft/licenses/pdf-backend/hayro-interpret/assets/CGATS_LICENSE.txt
install -Dm644 payload/usr/share/doc/pdfcraft/licenses/pdf-backend/hayro-interpret/assets/LICENSE_FOXIT %{buildroot}%{_licensedir}/pdfcraft/licenses/pdf-backend/hayro-interpret/assets/LICENSE_FOXIT
install -Dm644 payload/usr/share/doc/pdfcraft/licenses/pdf-backend/hayro-jbig2/LICENSE-APACHE %{buildroot}%{_licensedir}/pdfcraft/licenses/pdf-backend/hayro-jbig2/LICENSE-APACHE
install -Dm644 payload/usr/share/doc/pdfcraft/licenses/pdf-backend/hayro-jbig2/LICENSE-MIT %{buildroot}%{_licensedir}/pdfcraft/licenses/pdf-backend/hayro-jbig2/LICENSE-MIT
install -Dm644 payload/usr/share/doc/pdfcraft/licenses/pdf-backend/hayro-syntax/LICENSE-APACHE %{buildroot}%{_licensedir}/pdfcraft/licenses/pdf-backend/hayro-syntax/LICENSE-APACHE
install -Dm644 payload/usr/share/doc/pdfcraft/licenses/pdf-backend/hayro-syntax/LICENSE-MIT %{buildroot}%{_licensedir}/pdfcraft/licenses/pdf-backend/hayro-syntax/LICENSE-MIT
install -Dm644 payload/usr/share/doc/pdfcraft/licenses/pdf-backend/hayro/LICENSE-APACHE %{buildroot}%{_licensedir}/pdfcraft/licenses/pdf-backend/hayro/LICENSE-APACHE
install -Dm644 payload/usr/share/doc/pdfcraft/licenses/pdf-backend/hayro/LICENSE-MIT %{buildroot}%{_licensedir}/pdfcraft/licenses/pdf-backend/hayro/LICENSE-MIT
install -Dm644 payload/usr/share/doc/pdfcraft/licenses/prc-rs-LICENSE.txt %{buildroot}%{_licensedir}/pdfcraft/licenses/prc-rs-LICENSE.txt
install -Dm644 payload/usr/share/icons/hicolor/128x128/apps/ai.storyteller.pdfcraft.png %{buildroot}%{_datadir}/icons/hicolor/128x128/apps/ai.storyteller.pdfcraft.png
install -Dm644 payload/usr/share/icons/hicolor/16x16/apps/ai.storyteller.pdfcraft.png %{buildroot}%{_datadir}/icons/hicolor/16x16/apps/ai.storyteller.pdfcraft.png
install -Dm644 payload/usr/share/icons/hicolor/24x24/apps/ai.storyteller.pdfcraft.png %{buildroot}%{_datadir}/icons/hicolor/24x24/apps/ai.storyteller.pdfcraft.png
install -Dm644 payload/usr/share/icons/hicolor/256x256/apps/ai.storyteller.pdfcraft.png %{buildroot}%{_datadir}/icons/hicolor/256x256/apps/ai.storyteller.pdfcraft.png
install -Dm644 payload/usr/share/icons/hicolor/32x32/apps/ai.storyteller.pdfcraft.png %{buildroot}%{_datadir}/icons/hicolor/32x32/apps/ai.storyteller.pdfcraft.png
install -Dm644 payload/usr/share/icons/hicolor/48x48/apps/ai.storyteller.pdfcraft.png %{buildroot}%{_datadir}/icons/hicolor/48x48/apps/ai.storyteller.pdfcraft.png
install -Dm644 payload/usr/share/icons/hicolor/512x512/apps/ai.storyteller.pdfcraft.png %{buildroot}%{_datadir}/icons/hicolor/512x512/apps/ai.storyteller.pdfcraft.png
install -Dm644 payload/usr/share/icons/hicolor/64x64/apps/ai.storyteller.pdfcraft.png %{buildroot}%{_datadir}/icons/hicolor/64x64/apps/ai.storyteller.pdfcraft.png
install -Dm644 payload/usr/share/icons/hicolor/scalable/apps/ai.storyteller.pdfcraft.svg %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/ai.storyteller.pdfcraft.svg
install -Dm644 payload/usr/share/metainfo/ai.storyteller.pdfcraft.metainfo.xml %{buildroot}%{_datadir}/metainfo/ai.storyteller.pdfcraft.metainfo.xml
install -Dm644 payload/usr/share/mime/packages/ai.storyteller.pdfcraft.xml %{buildroot}%{_datadir}/mime/packages/ai.storyteller.pdfcraft.xml
install -Dm644 payload/usr/share/pdfcraft/models/ATTRIBUTION.txt %{buildroot}%{_datadir}/pdfcraft/models/ATTRIBUTION.txt
install -Dm644 payload/usr/share/pdfcraft/models/text-detection.onnx %{buildroot}%{_datadir}/pdfcraft/models/text-detection.onnx
install -Dm644 payload/usr/share/pdfcraft/models/text-detection.onnx.LICENCE.txt %{buildroot}%{_datadir}/pdfcraft/models/text-detection.onnx.LICENCE.txt
install -Dm644 payload/usr/share/pdfcraft/models/text-recognition.onnx %{buildroot}%{_datadir}/pdfcraft/models/text-recognition.onnx
install -Dm644 payload/usr/share/pdfcraft/models/text-recognition.onnx.LICENCE.txt %{buildroot}%{_datadir}/pdfcraft/models/text-recognition.onnx.LICENCE.txt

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
%license %{_licensedir}/pdfcraft/LICENSE-APACHE
%license %{_licensedir}/pdfcraft/LICENSE-MIT
%license %{_licensedir}/pdfcraft/NOTICE
%license %{_licensedir}/pdfcraft/OFL-*
%license %{_licensedir}/pdfcraft/licenses/*
%doc %{_docdir}/pdfcraft/ATTRIBUTION.md
%doc %{_docdir}/pdfcraft/README.md
%{_bindir}/pdfcraft
%{_bindir}/pdfcraft-cli
%{_datadir}/applications/ai.storyteller.pdfcraft.desktop
%{_datadir}/icons/hicolor/*/apps/ai.storyteller.pdfcraft.png
%{_datadir}/icons/hicolor/*/apps/ai.storyteller.pdfcraft.svg
%{_datadir}/metainfo/ai.storyteller.pdfcraft.metainfo.xml
%{_datadir}/mime/packages/ai.storyteller.pdfcraft.xml
%{_datadir}/pdfcraft/models/ATTRIBUTION.txt
%{_datadir}/pdfcraft/models/text-detection.onnx
%{_datadir}/pdfcraft/models/text-detection.onnx.LICENCE.txt
%{_datadir}/pdfcraft/models/text-recognition.onnx
%{_datadir}/pdfcraft/models/text-recognition.onnx.LICENCE.txt

%changelog
* Thu Dec 03 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.23.2-1
- update to 0.23.2

* Mon Nov 30 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.23.0-1
- update to 0.23.0

* Mon Nov 23 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.22.0-1
- update to 0.22.0

* Thu Nov 12 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.21.1-1
- update to 0.21.1

* Mon Nov 09 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.20.0-1
- update to 0.20.0

* Sat Nov 07 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.19.0-1
- update to 0.19.0

* Thu Nov 05 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.18.2-1
- update to 0.18.2

* Tue Nov 03 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.18.0-1
- update to 0.18.0

* Mon Nov 02 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.17.0-1
- update to 0.17.0

* Sat Oct 31 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.16.1-1
- update to 0.16.1

* Wed Oct 28 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.15.0-1
- update to 0.15.0

* Sun Oct 25 2026 Gustavo Bosmak <gustavo.bosmak@gmail.com> - 0.14.0-1
- update to 0.14.0

* Sun Oct 25 2026 Gustavo Bosmak <gustavo.bosmak@gmail.com> - 0.13.0-1
- initial COPR package (rebundle of the upstream RPM)
