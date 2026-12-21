%global debug_package %{nil}
# Upstream ships prebuilt, already-stripped binaries. Re-running strip on
# them would mutate the ELF section metadata and diverge from upstream's
# released bytes; disabling it keeps the shipped binaries bit-identical.
%global __strip /bin/true

Name:           vectorcraft
Version:        0.27.0
Release:        1%{?dist}
Summary:        Open-source vector illustration app
License:        MIT OR Apache-2.0
URL:            https://github.com/storytold/vectorcraft
# Upstream publishes a prebuilt RPM for Linux. We rebundle its payload:
# the very same binaries and desktop integration, repacked with Fedora's
# directory layout (licenses under /usr/share/licenses, docs under
# /usr/share/doc) so the app can be installed straight from this project.
Source0:        https://github.com/storytold/vectorcraft/releases/download/v%{version}/vectorcraft-%{version}-linux-x86_64.rpm
# Upstream's checksum list, used in the prep section to verify Source0.
Source1:        https://github.com/storytold/vectorcraft/releases/download/v%{version}/SHA256SUMS.txt

# Upstream's own RPM requires its libraries explicitly, so we do the
# same: the sonames it lists are translated into the Fedora packages
# that provide them. Some of them are loaded with dlopen() at runtime,
# so rpm's automatic ELF dependency detection does not see them.
Requires:       libxkbcommon
Requires:       (vulkan-loader or mesa-libEGL)

# Upstream only publishes x86_64 Linux builds.
ExclusiveArch:  x86_64

%description
VectorCraft is an open-source vector illustration app. Draw with pen, shape and brush tools, style art with fills, strokes, gradients and live effects, lay out artboards and type, and open and save SVG and PDF.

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
install -Dm755 payload/usr/bin/vectorcraft %{buildroot}%{_bindir}/vectorcraft
install -Dm755 payload/usr/bin/vectorcraft-cli %{buildroot}%{_bindir}/vectorcraft-cli
install -Dm644 payload/usr/share/applications/ai.storyteller.vectorcraft.desktop %{buildroot}%{_datadir}/applications/ai.storyteller.vectorcraft.desktop
install -Dm644 payload/usr/share/doc/vectorcraft/ASSETS.md %{buildroot}%{_docdir}/vectorcraft/ASSETS.md
install -Dm644 payload/usr/share/doc/vectorcraft/LICENSE-APACHE %{buildroot}%{_licensedir}/vectorcraft/LICENSE-APACHE
install -Dm644 payload/usr/share/doc/vectorcraft/LICENSE-MIT %{buildroot}%{_licensedir}/vectorcraft/LICENSE-MIT
install -Dm644 payload/usr/share/doc/vectorcraft/NOTICE %{buildroot}%{_licensedir}/vectorcraft/NOTICE
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-biz-ud-mincho.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-biz-ud-mincho.txt
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-biz-ud-pgothic.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-biz-ud-pgothic.txt
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-caladea.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-caladea.txt
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-carlito.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-carlito.txt
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-inter.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-inter.txt
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-lato.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-lato.txt
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-liberation-mono.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-liberation-mono.txt
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-liberation-sans.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-liberation-sans.txt
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-liberation-serif.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-liberation-serif.txt
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-lxgw-wenkai-lite.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-lxgw-wenkai-lite.txt
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-merriweather.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-merriweather.txt
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-montserrat.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-montserrat.txt
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-nanum-gothic.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-nanum-gothic.txt
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-noto-sans-arabic.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-noto-sans-arabic.txt
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-noto-sans-bengali.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-noto-sans-bengali.txt
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-noto-sans-cjk-sc.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-noto-sans-cjk-sc.txt
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-noto-sans-condensed.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-noto-sans-condensed.txt
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-noto-sans-devanagari.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-noto-sans-devanagari.txt
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-noto-sans-georgian.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-noto-sans-georgian.txt
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-noto-sans-gujarati.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-noto-sans-gujarati.txt
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-noto-sans-gurmukhi.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-noto-sans-gurmukhi.txt
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-noto-sans-hebrew.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-noto-sans-hebrew.txt
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-noto-sans-kannada.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-noto-sans-kannada.txt
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-noto-sans-lao.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-noto-sans-lao.txt
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-noto-sans-malayalam.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-noto-sans-malayalam.txt
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-noto-sans-oriya.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-noto-sans-oriya.txt
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-noto-sans-symbols-2.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-noto-sans-symbols-2.txt
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-noto-sans-symbols.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-noto-sans-symbols.txt
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-noto-sans-tamil.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-noto-sans-tamil.txt
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-noto-sans-telugu.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-noto-sans-telugu.txt
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-noto-sans-thai.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-noto-sans-thai.txt
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-nunito-sans.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-nunito-sans.txt
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-open-sans.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-open-sans.txt
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-playfair-display.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-playfair-display.txt
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-poppins.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-poppins.txt
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-roboto.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-roboto.txt
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-shippori-mincho.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-shippori-mincho.txt
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-source-sans-3.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-source-sans-3.txt
install -Dm644 payload/usr/share/doc/vectorcraft/OFL-source-serif-4.txt %{buildroot}%{_licensedir}/vectorcraft/OFL-source-serif-4.txt
install -Dm644 payload/usr/share/doc/vectorcraft/README.md %{buildroot}%{_docdir}/vectorcraft/README.md
install -Dm644 payload/usr/share/doc/vectorcraft/licenses/acadrust-0.6.6/LICENSE %{buildroot}%{_licensedir}/vectorcraft/licenses/acadrust-0.6.6/LICENSE
install -Dm644 payload/usr/share/doc/vectorcraft/licenses/acadrust-0.6.6/THIRD_PARTY_NOTICES.md %{buildroot}%{_licensedir}/vectorcraft/licenses/acadrust-0.6.6/THIRD_PARTY_NOTICES.md
install -Dm644 payload/usr/share/doc/vectorcraft/licenses/jpeg-encoder-0.6.1/IJG-NOTICE.txt %{buildroot}%{_licensedir}/vectorcraft/licenses/jpeg-encoder-0.6.1/IJG-NOTICE.txt
install -Dm644 payload/usr/share/doc/vectorcraft/licenses/jpeg-encoder-0.6.1/LICENSE-APACHE %{buildroot}%{_licensedir}/vectorcraft/licenses/jpeg-encoder-0.6.1/LICENSE-APACHE
install -Dm644 payload/usr/share/doc/vectorcraft/licenses/jpeg-encoder-0.6.1/LICENSE-MIT %{buildroot}%{_licensedir}/vectorcraft/licenses/jpeg-encoder-0.6.1/LICENSE-MIT
install -Dm644 payload/usr/share/doc/vectorcraft/licenses/jpeg-encoder-0.6.1/SIMD-NOTICE.txt %{buildroot}%{_licensedir}/vectorcraft/licenses/jpeg-encoder-0.6.1/SIMD-NOTICE.txt
install -Dm644 payload/usr/share/doc/vectorcraft/licenses/jpeg-encoder-0.6.1/SOURCE.json %{buildroot}%{_licensedir}/vectorcraft/licenses/jpeg-encoder-0.6.1/SOURCE.json
install -Dm644 payload/usr/share/doc/vectorcraft/licenses/pdf-backend/hayro-cmap/LICENSE-APACHE %{buildroot}%{_licensedir}/vectorcraft/licenses/pdf-backend/hayro-cmap/LICENSE-APACHE
install -Dm644 payload/usr/share/doc/vectorcraft/licenses/pdf-backend/hayro-cmap/LICENSE-MIT %{buildroot}%{_licensedir}/vectorcraft/licenses/pdf-backend/hayro-cmap/LICENSE-MIT
install -Dm644 payload/usr/share/doc/vectorcraft/licenses/pdf-backend/hayro-cmap/LICENSE.txt %{buildroot}%{_licensedir}/vectorcraft/licenses/pdf-backend/hayro-cmap/LICENSE.txt
install -Dm644 payload/usr/share/doc/vectorcraft/licenses/pdf-backend/hayro-interpret/LICENSE-APACHE %{buildroot}%{_licensedir}/vectorcraft/licenses/pdf-backend/hayro-interpret/LICENSE-APACHE
install -Dm644 payload/usr/share/doc/vectorcraft/licenses/pdf-backend/hayro-interpret/LICENSE-MIT %{buildroot}%{_licensedir}/vectorcraft/licenses/pdf-backend/hayro-interpret/LICENSE-MIT
install -Dm644 payload/usr/share/doc/vectorcraft/licenses/pdf-backend/hayro-interpret/assets/CGATS_LICENSE.txt %{buildroot}%{_licensedir}/vectorcraft/licenses/pdf-backend/hayro-interpret/assets/CGATS_LICENSE.txt
install -Dm644 payload/usr/share/doc/vectorcraft/licenses/pdf-backend/hayro-interpret/assets/LICENSE_FOXIT %{buildroot}%{_licensedir}/vectorcraft/licenses/pdf-backend/hayro-interpret/assets/LICENSE_FOXIT
install -Dm644 payload/usr/share/doc/vectorcraft/licenses/pdf-backend/hayro-jbig2/LICENSE-APACHE %{buildroot}%{_licensedir}/vectorcraft/licenses/pdf-backend/hayro-jbig2/LICENSE-APACHE
install -Dm644 payload/usr/share/doc/vectorcraft/licenses/pdf-backend/hayro-jbig2/LICENSE-MIT %{buildroot}%{_licensedir}/vectorcraft/licenses/pdf-backend/hayro-jbig2/LICENSE-MIT
install -Dm644 payload/usr/share/doc/vectorcraft/licenses/pdf-backend/hayro-syntax/LICENSE-APACHE %{buildroot}%{_licensedir}/vectorcraft/licenses/pdf-backend/hayro-syntax/LICENSE-APACHE
install -Dm644 payload/usr/share/doc/vectorcraft/licenses/pdf-backend/hayro-syntax/LICENSE-MIT %{buildroot}%{_licensedir}/vectorcraft/licenses/pdf-backend/hayro-syntax/LICENSE-MIT
install -Dm644 payload/usr/share/icons/hicolor/128x128/apps/ai.storyteller.vectorcraft.png %{buildroot}%{_datadir}/icons/hicolor/128x128/apps/ai.storyteller.vectorcraft.png
install -Dm644 payload/usr/share/icons/hicolor/16x16/apps/ai.storyteller.vectorcraft.png %{buildroot}%{_datadir}/icons/hicolor/16x16/apps/ai.storyteller.vectorcraft.png
install -Dm644 payload/usr/share/icons/hicolor/24x24/apps/ai.storyteller.vectorcraft.png %{buildroot}%{_datadir}/icons/hicolor/24x24/apps/ai.storyteller.vectorcraft.png
install -Dm644 payload/usr/share/icons/hicolor/256x256/apps/ai.storyteller.vectorcraft.png %{buildroot}%{_datadir}/icons/hicolor/256x256/apps/ai.storyteller.vectorcraft.png
install -Dm644 payload/usr/share/icons/hicolor/32x32/apps/ai.storyteller.vectorcraft.png %{buildroot}%{_datadir}/icons/hicolor/32x32/apps/ai.storyteller.vectorcraft.png
install -Dm644 payload/usr/share/icons/hicolor/48x48/apps/ai.storyteller.vectorcraft.png %{buildroot}%{_datadir}/icons/hicolor/48x48/apps/ai.storyteller.vectorcraft.png
install -Dm644 payload/usr/share/icons/hicolor/512x512/apps/ai.storyteller.vectorcraft.png %{buildroot}%{_datadir}/icons/hicolor/512x512/apps/ai.storyteller.vectorcraft.png
install -Dm644 payload/usr/share/icons/hicolor/64x64/apps/ai.storyteller.vectorcraft.png %{buildroot}%{_datadir}/icons/hicolor/64x64/apps/ai.storyteller.vectorcraft.png
install -Dm644 payload/usr/share/icons/hicolor/scalable/apps/ai.storyteller.vectorcraft.svg %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/ai.storyteller.vectorcraft.svg
install -Dm644 payload/usr/share/metainfo/ai.storyteller.vectorcraft.metainfo.xml %{buildroot}%{_datadir}/metainfo/ai.storyteller.vectorcraft.metainfo.xml
install -Dm644 payload/usr/share/mime/packages/ai.storyteller.vectorcraft.xml %{buildroot}%{_datadir}/mime/packages/ai.storyteller.vectorcraft.xml
install -Dm644 payload/usr/share/vectorcraft/fonts/biz-ud-mincho/BIZUDMincho-Regular.ttf %{buildroot}%{_datadir}/vectorcraft/fonts/biz-ud-mincho/BIZUDMincho-Regular.ttf
install -Dm644 payload/usr/share/vectorcraft/fonts/biz-ud-mincho/OFL.txt %{buildroot}%{_datadir}/vectorcraft/fonts/biz-ud-mincho/OFL.txt
install -Dm644 payload/usr/share/vectorcraft/fonts/biz-ud-pgothic/BIZUDPGothic-Bold.ttf %{buildroot}%{_datadir}/vectorcraft/fonts/biz-ud-pgothic/BIZUDPGothic-Bold.ttf
install -Dm644 payload/usr/share/vectorcraft/fonts/biz-ud-pgothic/BIZUDPGothic-Regular.ttf %{buildroot}%{_datadir}/vectorcraft/fonts/biz-ud-pgothic/BIZUDPGothic-Regular.ttf
install -Dm644 payload/usr/share/vectorcraft/fonts/biz-ud-pgothic/OFL.txt %{buildroot}%{_datadir}/vectorcraft/fonts/biz-ud-pgothic/OFL.txt
install -Dm644 payload/usr/share/vectorcraft/fonts/bundled/Inter-Medium.ttf %{buildroot}%{_datadir}/vectorcraft/fonts/bundled/Inter-Medium.ttf
install -Dm644 payload/usr/share/vectorcraft/fonts/bundled/Inter-Regular.ttf %{buildroot}%{_datadir}/vectorcraft/fonts/bundled/Inter-Regular.ttf
install -Dm644 payload/usr/share/vectorcraft/fonts/bundled/Inter-SemiBold.ttf %{buildroot}%{_datadir}/vectorcraft/fonts/bundled/Inter-SemiBold.ttf
install -Dm644 payload/usr/share/vectorcraft/fonts/bundled/JetBrainsMono-Regular.ttf %{buildroot}%{_datadir}/vectorcraft/fonts/bundled/JetBrainsMono-Regular.ttf
install -Dm644 payload/usr/share/vectorcraft/fonts/bundled/OFL-Inter.txt %{buildroot}%{_datadir}/vectorcraft/fonts/bundled/OFL-Inter.txt
install -Dm644 payload/usr/share/vectorcraft/fonts/bundled/OFL-JetBrainsMono.txt %{buildroot}%{_datadir}/vectorcraft/fonts/bundled/OFL-JetBrainsMono.txt
install -Dm644 payload/usr/share/vectorcraft/fonts/bundled/OFL-SourceSans3.txt %{buildroot}%{_datadir}/vectorcraft/fonts/bundled/OFL-SourceSans3.txt
install -Dm644 payload/usr/share/vectorcraft/fonts/bundled/OFL-SourceSerif4.txt %{buildroot}%{_datadir}/vectorcraft/fonts/bundled/OFL-SourceSerif4.txt
install -Dm644 payload/usr/share/vectorcraft/fonts/bundled/SourceSans3-Bold.ttf %{buildroot}%{_datadir}/vectorcraft/fonts/bundled/SourceSans3-Bold.ttf
install -Dm644 payload/usr/share/vectorcraft/fonts/bundled/SourceSans3-It.ttf %{buildroot}%{_datadir}/vectorcraft/fonts/bundled/SourceSans3-It.ttf
install -Dm644 payload/usr/share/vectorcraft/fonts/bundled/SourceSans3-Semibold.ttf %{buildroot}%{_datadir}/vectorcraft/fonts/bundled/SourceSans3-Semibold.ttf
install -Dm644 payload/usr/share/vectorcraft/fonts/bundled/SourceSerif4-Regular.ttf %{buildroot}%{_datadir}/vectorcraft/fonts/bundled/SourceSerif4-Regular.ttf
install -Dm644 payload/usr/share/vectorcraft/fonts/id.txt %{buildroot}%{_datadir}/vectorcraft/fonts/id.txt
install -Dm644 payload/usr/share/vectorcraft/fonts/nanum-gothic/NanumGothic-Regular.ttf %{buildroot}%{_datadir}/vectorcraft/fonts/nanum-gothic/NanumGothic-Regular.ttf
install -Dm644 payload/usr/share/vectorcraft/fonts/nanum-gothic/OFL.txt %{buildroot}%{_datadir}/vectorcraft/fonts/nanum-gothic/OFL.txt
install -Dm644 payload/usr/share/vectorcraft/fonts/noto-sans-arabic/NotoSansArabic.ttf %{buildroot}%{_datadir}/vectorcraft/fonts/noto-sans-arabic/NotoSansArabic.ttf
install -Dm644 payload/usr/share/vectorcraft/fonts/noto-sans-arabic/OFL.txt %{buildroot}%{_datadir}/vectorcraft/fonts/noto-sans-arabic/OFL.txt
install -Dm644 payload/usr/share/vectorcraft/fonts/noto-sans-bengali/NotoSansBengali.ttf %{buildroot}%{_datadir}/vectorcraft/fonts/noto-sans-bengali/NotoSansBengali.ttf
install -Dm644 payload/usr/share/vectorcraft/fonts/noto-sans-bengali/OFL.txt %{buildroot}%{_datadir}/vectorcraft/fonts/noto-sans-bengali/OFL.txt
install -Dm644 payload/usr/share/vectorcraft/fonts/noto-sans-cjk-sc/NotoSansCJKsc-Regular.otf %{buildroot}%{_datadir}/vectorcraft/fonts/noto-sans-cjk-sc/NotoSansCJKsc-Regular.otf
install -Dm644 payload/usr/share/vectorcraft/fonts/noto-sans-cjk-sc/OFL.txt %{buildroot}%{_datadir}/vectorcraft/fonts/noto-sans-cjk-sc/OFL.txt
install -Dm644 payload/usr/share/vectorcraft/fonts/noto-sans-devanagari/NotoSansDevanagari-Regular.ttf %{buildroot}%{_datadir}/vectorcraft/fonts/noto-sans-devanagari/NotoSansDevanagari-Regular.ttf
install -Dm644 payload/usr/share/vectorcraft/fonts/noto-sans-devanagari/OFL.txt %{buildroot}%{_datadir}/vectorcraft/fonts/noto-sans-devanagari/OFL.txt
install -Dm644 payload/usr/share/vectorcraft/fonts/noto-sans-georgian/NotoSansGeorgian.ttf %{buildroot}%{_datadir}/vectorcraft/fonts/noto-sans-georgian/NotoSansGeorgian.ttf
install -Dm644 payload/usr/share/vectorcraft/fonts/noto-sans-georgian/OFL.txt %{buildroot}%{_datadir}/vectorcraft/fonts/noto-sans-georgian/OFL.txt
install -Dm644 payload/usr/share/vectorcraft/fonts/noto-sans-gujarati/NotoSansGujarati.ttf %{buildroot}%{_datadir}/vectorcraft/fonts/noto-sans-gujarati/NotoSansGujarati.ttf
install -Dm644 payload/usr/share/vectorcraft/fonts/noto-sans-gujarati/OFL.txt %{buildroot}%{_datadir}/vectorcraft/fonts/noto-sans-gujarati/OFL.txt
install -Dm644 payload/usr/share/vectorcraft/fonts/noto-sans-gurmukhi/NotoSansGurmukhi.ttf %{buildroot}%{_datadir}/vectorcraft/fonts/noto-sans-gurmukhi/NotoSansGurmukhi.ttf
install -Dm644 payload/usr/share/vectorcraft/fonts/noto-sans-gurmukhi/OFL.txt %{buildroot}%{_datadir}/vectorcraft/fonts/noto-sans-gurmukhi/OFL.txt
install -Dm644 payload/usr/share/vectorcraft/fonts/noto-sans-hebrew/NotoSansHebrew-Regular.ttf %{buildroot}%{_datadir}/vectorcraft/fonts/noto-sans-hebrew/NotoSansHebrew-Regular.ttf
install -Dm644 payload/usr/share/vectorcraft/fonts/noto-sans-hebrew/OFL.txt %{buildroot}%{_datadir}/vectorcraft/fonts/noto-sans-hebrew/OFL.txt
install -Dm644 payload/usr/share/vectorcraft/fonts/noto-sans-kannada/NotoSansKannada.ttf %{buildroot}%{_datadir}/vectorcraft/fonts/noto-sans-kannada/NotoSansKannada.ttf
install -Dm644 payload/usr/share/vectorcraft/fonts/noto-sans-kannada/OFL.txt %{buildroot}%{_datadir}/vectorcraft/fonts/noto-sans-kannada/OFL.txt
install -Dm644 payload/usr/share/vectorcraft/fonts/noto-sans-lao/NotoSansLao.ttf %{buildroot}%{_datadir}/vectorcraft/fonts/noto-sans-lao/NotoSansLao.ttf
install -Dm644 payload/usr/share/vectorcraft/fonts/noto-sans-lao/OFL.txt %{buildroot}%{_datadir}/vectorcraft/fonts/noto-sans-lao/OFL.txt
install -Dm644 payload/usr/share/vectorcraft/fonts/noto-sans-malayalam/NotoSansMalayalam.ttf %{buildroot}%{_datadir}/vectorcraft/fonts/noto-sans-malayalam/NotoSansMalayalam.ttf
install -Dm644 payload/usr/share/vectorcraft/fonts/noto-sans-malayalam/OFL.txt %{buildroot}%{_datadir}/vectorcraft/fonts/noto-sans-malayalam/OFL.txt
install -Dm644 payload/usr/share/vectorcraft/fonts/noto-sans-oriya/NotoSansOriya.ttf %{buildroot}%{_datadir}/vectorcraft/fonts/noto-sans-oriya/NotoSansOriya.ttf
install -Dm644 payload/usr/share/vectorcraft/fonts/noto-sans-oriya/OFL.txt %{buildroot}%{_datadir}/vectorcraft/fonts/noto-sans-oriya/OFL.txt
install -Dm644 payload/usr/share/vectorcraft/fonts/noto-sans-symbols-2/NotoSansSymbols2-Regular.ttf %{buildroot}%{_datadir}/vectorcraft/fonts/noto-sans-symbols-2/NotoSansSymbols2-Regular.ttf
install -Dm644 payload/usr/share/vectorcraft/fonts/noto-sans-symbols-2/OFL.txt %{buildroot}%{_datadir}/vectorcraft/fonts/noto-sans-symbols-2/OFL.txt
install -Dm644 payload/usr/share/vectorcraft/fonts/noto-sans-symbols/NotoSansSymbols.ttf %{buildroot}%{_datadir}/vectorcraft/fonts/noto-sans-symbols/NotoSansSymbols.ttf
install -Dm644 payload/usr/share/vectorcraft/fonts/noto-sans-symbols/OFL.txt %{buildroot}%{_datadir}/vectorcraft/fonts/noto-sans-symbols/OFL.txt
install -Dm644 payload/usr/share/vectorcraft/fonts/noto-sans-tamil/NotoSansTamil.ttf %{buildroot}%{_datadir}/vectorcraft/fonts/noto-sans-tamil/NotoSansTamil.ttf
install -Dm644 payload/usr/share/vectorcraft/fonts/noto-sans-tamil/OFL.txt %{buildroot}%{_datadir}/vectorcraft/fonts/noto-sans-tamil/OFL.txt
install -Dm644 payload/usr/share/vectorcraft/fonts/noto-sans-telugu/NotoSansTelugu.ttf %{buildroot}%{_datadir}/vectorcraft/fonts/noto-sans-telugu/NotoSansTelugu.ttf
install -Dm644 payload/usr/share/vectorcraft/fonts/noto-sans-telugu/OFL.txt %{buildroot}%{_datadir}/vectorcraft/fonts/noto-sans-telugu/OFL.txt
install -Dm644 payload/usr/share/vectorcraft/fonts/noto-sans-thai/NotoSansThai.ttf %{buildroot}%{_datadir}/vectorcraft/fonts/noto-sans-thai/NotoSansThai.ttf
install -Dm644 payload/usr/share/vectorcraft/fonts/noto-sans-thai/OFL.txt %{buildroot}%{_datadir}/vectorcraft/fonts/noto-sans-thai/OFL.txt
install -Dm644 payload/usr/share/vectorcraft/fonts/shippori-mincho/OFL.txt %{buildroot}%{_datadir}/vectorcraft/fonts/shippori-mincho/OFL.txt
install -Dm644 payload/usr/share/vectorcraft/fonts/shippori-mincho/ShipporiMincho-Regular.ttf %{buildroot}%{_datadir}/vectorcraft/fonts/shippori-mincho/ShipporiMincho-Regular.ttf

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
%license %{_licensedir}/vectorcraft/LICENSE-APACHE
%license %{_licensedir}/vectorcraft/LICENSE-MIT
%license %{_licensedir}/vectorcraft/NOTICE
%license %{_licensedir}/vectorcraft/OFL-*
%license %{_licensedir}/vectorcraft/licenses/*
%doc %{_docdir}/vectorcraft/ASSETS.md
%doc %{_docdir}/vectorcraft/README.md
%{_bindir}/vectorcraft
%{_bindir}/vectorcraft-cli
%{_datadir}/applications/ai.storyteller.vectorcraft.desktop
%{_datadir}/icons/hicolor/*/apps/ai.storyteller.vectorcraft.png
%{_datadir}/icons/hicolor/*/apps/ai.storyteller.vectorcraft.svg
%{_datadir}/metainfo/ai.storyteller.vectorcraft.metainfo.xml
%{_datadir}/mime/packages/ai.storyteller.vectorcraft.xml
%{_datadir}/vectorcraft/fonts/biz-ud-mincho/BIZUDMincho-Regular.ttf
%{_datadir}/vectorcraft/fonts/biz-ud-mincho/OFL.txt
%{_datadir}/vectorcraft/fonts/biz-ud-pgothic/BIZUDPGothic-Bold.ttf
%{_datadir}/vectorcraft/fonts/biz-ud-pgothic/BIZUDPGothic-Regular.ttf
%{_datadir}/vectorcraft/fonts/biz-ud-pgothic/OFL.txt
%{_datadir}/vectorcraft/fonts/bundled/Inter-Medium.ttf
%{_datadir}/vectorcraft/fonts/bundled/Inter-Regular.ttf
%{_datadir}/vectorcraft/fonts/bundled/Inter-SemiBold.ttf
%{_datadir}/vectorcraft/fonts/bundled/JetBrainsMono-Regular.ttf
%{_datadir}/vectorcraft/fonts/bundled/OFL-Inter.txt
%{_datadir}/vectorcraft/fonts/bundled/OFL-JetBrainsMono.txt
%{_datadir}/vectorcraft/fonts/bundled/OFL-SourceSans3.txt
%{_datadir}/vectorcraft/fonts/bundled/OFL-SourceSerif4.txt
%{_datadir}/vectorcraft/fonts/bundled/SourceSans3-Bold.ttf
%{_datadir}/vectorcraft/fonts/bundled/SourceSans3-It.ttf
%{_datadir}/vectorcraft/fonts/bundled/SourceSans3-Semibold.ttf
%{_datadir}/vectorcraft/fonts/bundled/SourceSerif4-Regular.ttf
%{_datadir}/vectorcraft/fonts/id.txt
%{_datadir}/vectorcraft/fonts/nanum-gothic/NanumGothic-Regular.ttf
%{_datadir}/vectorcraft/fonts/nanum-gothic/OFL.txt
%{_datadir}/vectorcraft/fonts/noto-sans-arabic/NotoSansArabic.ttf
%{_datadir}/vectorcraft/fonts/noto-sans-arabic/OFL.txt
%{_datadir}/vectorcraft/fonts/noto-sans-bengali/NotoSansBengali.ttf
%{_datadir}/vectorcraft/fonts/noto-sans-bengali/OFL.txt
%{_datadir}/vectorcraft/fonts/noto-sans-cjk-sc/NotoSansCJKsc-Regular.otf
%{_datadir}/vectorcraft/fonts/noto-sans-cjk-sc/OFL.txt
%{_datadir}/vectorcraft/fonts/noto-sans-devanagari/NotoSansDevanagari-Regular.ttf
%{_datadir}/vectorcraft/fonts/noto-sans-devanagari/OFL.txt
%{_datadir}/vectorcraft/fonts/noto-sans-georgian/NotoSansGeorgian.ttf
%{_datadir}/vectorcraft/fonts/noto-sans-georgian/OFL.txt
%{_datadir}/vectorcraft/fonts/noto-sans-gujarati/NotoSansGujarati.ttf
%{_datadir}/vectorcraft/fonts/noto-sans-gujarati/OFL.txt
%{_datadir}/vectorcraft/fonts/noto-sans-gurmukhi/NotoSansGurmukhi.ttf
%{_datadir}/vectorcraft/fonts/noto-sans-gurmukhi/OFL.txt
%{_datadir}/vectorcraft/fonts/noto-sans-hebrew/NotoSansHebrew-Regular.ttf
%{_datadir}/vectorcraft/fonts/noto-sans-hebrew/OFL.txt
%{_datadir}/vectorcraft/fonts/noto-sans-kannada/NotoSansKannada.ttf
%{_datadir}/vectorcraft/fonts/noto-sans-kannada/OFL.txt
%{_datadir}/vectorcraft/fonts/noto-sans-lao/NotoSansLao.ttf
%{_datadir}/vectorcraft/fonts/noto-sans-lao/OFL.txt
%{_datadir}/vectorcraft/fonts/noto-sans-malayalam/NotoSansMalayalam.ttf
%{_datadir}/vectorcraft/fonts/noto-sans-malayalam/OFL.txt
%{_datadir}/vectorcraft/fonts/noto-sans-oriya/NotoSansOriya.ttf
%{_datadir}/vectorcraft/fonts/noto-sans-oriya/OFL.txt
%{_datadir}/vectorcraft/fonts/noto-sans-symbols-2/NotoSansSymbols2-Regular.ttf
%{_datadir}/vectorcraft/fonts/noto-sans-symbols-2/OFL.txt
%{_datadir}/vectorcraft/fonts/noto-sans-symbols/NotoSansSymbols.ttf
%{_datadir}/vectorcraft/fonts/noto-sans-symbols/OFL.txt
%{_datadir}/vectorcraft/fonts/noto-sans-tamil/NotoSansTamil.ttf
%{_datadir}/vectorcraft/fonts/noto-sans-tamil/OFL.txt
%{_datadir}/vectorcraft/fonts/noto-sans-telugu/NotoSansTelugu.ttf
%{_datadir}/vectorcraft/fonts/noto-sans-telugu/OFL.txt
%{_datadir}/vectorcraft/fonts/noto-sans-thai/NotoSansThai.ttf
%{_datadir}/vectorcraft/fonts/noto-sans-thai/OFL.txt
%{_datadir}/vectorcraft/fonts/shippori-mincho/OFL.txt
%{_datadir}/vectorcraft/fonts/shippori-mincho/ShipporiMincho-Regular.ttf

%changelog
* Mon Dec 21 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.27.0-1
- update to 0.27.0

* Mon Dec 07 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.25.3-1
- update to 0.25.3

* Fri Dec 04 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.25.2-1
- update to 0.25.2

* Thu Nov 12 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.24.1-1
- update to 0.24.1

* Thu Nov 12 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.24.0-1
- update to 0.24.0

* Mon Nov 09 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.23.0-1
- update to 0.23.0

* Sat Nov 07 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.22.0-1
- update to 0.22.0

* Thu Nov 05 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.21.1-1
- update to 0.21.1

* Tue Nov 03 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.21.0-1
- update to 0.21.0

* Mon Nov 02 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.20.0-1
- update to 0.20.0

* Sat Oct 31 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.19.0-1
- update to 0.19.0

* Wed Oct 28 2026 github-actions[bot] <github-actions[bot]@users.noreply.github.com> - 0.18.0-1
- update to 0.18.0

* Sun Oct 25 2026 Gustavo Bosmak <gustavo.bosmak@gmail.com> - 0.17.0-1
- update to 0.17.0

* Sun Oct 25 2026 Gustavo Bosmak <gustavo.bosmak@gmail.com> - 0.16.0-1
- initial COPR package (rebundle of the upstream RPM)
