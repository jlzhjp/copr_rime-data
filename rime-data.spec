# rime-data: aggregated Rime schema data, assembled via rime/plum.
#
# All upstream repos are pinned to their default-branch HEAD as of 2026-08-24.
# Resync pins with: nu scripts/update-pins.nu

# BEGIN generated pins
%global plum_commit b1be1969f914cc005add4090631b855db00c2591
%global bopomofo_commit 6085c9a38a4a728047862b33d67eee18aa86f3b9
%global cangjie_commit 52d90a1b1312e74042b38c1cbc8142defbc53171
%global essay_commit e9b1a374a6ea015fca5bdd04318924b4483ac35a
%global luna_pinyin_commit 56b934b099dfbeab842320f13aa8b461a6ab3e42
%global prelude_commit 082425ea0684bca36474415d4a0e8db9b016487e
%global quick_commit 5dcdb9e353d314239e9c8cddc0f42d52da4837bb
%global stroke_commit 3a4b0f4013e2b4c14b1e80c92b1d4723eb65f39c
%global terra_pinyin_commit 8a2c895ad7ee8e2b137d91be77f18f86b04d7fc9
%global array_commit 557dbe38381de174fe96e53e9bf8c863a275307c
%global cantonese_commit 259f0e48bba840c3a2e0d117539e96937f3d89bc
%global combo_pinyin_commit 862894a75b6f7bce9038ed6fb8f1e906bb2b1e04
%global double_pinyin_commit 01a13287cbd27819be1c34fa1ddc1b3643d5001b
%global emoji_commit d1dbb424124fc50452a179300c7f287dbcc0db64
%global ipa_commit 22b71710e029bcb412e9197192a638ab11bc2abf
%global jyutping_commit ee5e72b2b50a6708162a0402b91f257323bf852b
%global middle_chinese_commit 582e144e525525ac2b6c2498097d7c7919e84174
%global pinyin_simp_commit 0c6861ef7420ee780270ca6d993d18d4101049d0
%global scj_commit cab5a0858765eff0553dd685a2d61d5536e9149c
%global soutzoe_commit beeaeca72d8e17dfd1e9af58680439e9012987dc
%global stenotype_commit bef930831ffe97846fa484a81014ad3e465a25c1
%global wubi_commit 152a0d3f3efe40cae216d1e3b338242446848d07
%global wugniu_commit 2818f4812af3b6f11fc0248fa8918966a3312d2c
%global schema_sources %{SOURCE1} %{SOURCE2} %{SOURCE3} %{SOURCE4} %{SOURCE5} %{SOURCE6} %{SOURCE7} %{SOURCE8} %{SOURCE9} %{SOURCE10} %{SOURCE11} %{SOURCE12} %{SOURCE13} %{SOURCE14} %{SOURCE15} %{SOURCE16} %{SOURCE17} %{SOURCE18} %{SOURCE19} %{SOURCE20} %{SOURCE21} %{SOURCE22}
# END generated pins

Name:           rime-data
Version:        1.0.20260824
Release:        %autorelease
Summary:        Data resources for Rime Input Method Engine

# Reviewed per schema in license-report.txt.
License:        Apache-2.0 AND CC-BY-4.0 AND ODbL-1.0 AND GPL-3.0-only AND LGPL-3.0-only
URL:            https://github.com/rime/plum
# URL fragments assign stable local filenames.
Source0:        %{url}/archive/%{plum_commit}/plum-%{plum_commit}.tar.gz#/plum.tar.gz

# BEGIN generated schema sources
Source1:        https://github.com/rime/rime-bopomofo/archive/%{bopomofo_commit}/rime-bopomofo-%{bopomofo_commit}.tar.gz#/bopomofo.tar.gz
Source2:        https://github.com/rime/rime-cangjie/archive/%{cangjie_commit}/rime-cangjie-%{cangjie_commit}.tar.gz#/cangjie.tar.gz
Source3:        https://github.com/rime/rime-essay/archive/%{essay_commit}/rime-essay-%{essay_commit}.tar.gz#/essay.tar.gz
Source4:        https://github.com/rime/rime-luna-pinyin/archive/%{luna_pinyin_commit}/rime-luna-pinyin-%{luna_pinyin_commit}.tar.gz#/luna-pinyin.tar.gz
Source5:        https://github.com/rime/rime-prelude/archive/%{prelude_commit}/rime-prelude-%{prelude_commit}.tar.gz#/prelude.tar.gz
Source6:        https://github.com/rime/rime-quick/archive/%{quick_commit}/rime-quick-%{quick_commit}.tar.gz#/quick.tar.gz
Source7:        https://github.com/rime/rime-stroke/archive/%{stroke_commit}/rime-stroke-%{stroke_commit}.tar.gz#/stroke.tar.gz
Source8:        https://github.com/rime/rime-terra-pinyin/archive/%{terra_pinyin_commit}/rime-terra-pinyin-%{terra_pinyin_commit}.tar.gz#/terra-pinyin.tar.gz
Source9:        https://github.com/rime/rime-array/archive/%{array_commit}/rime-array-%{array_commit}.tar.gz#/array.tar.gz
Source10:       https://github.com/rime/rime-cantonese/archive/%{cantonese_commit}/rime-cantonese-%{cantonese_commit}.tar.gz#/cantonese.tar.gz
Source11:       https://github.com/rime/rime-combo-pinyin/archive/%{combo_pinyin_commit}/rime-combo-pinyin-%{combo_pinyin_commit}.tar.gz#/combo-pinyin.tar.gz
Source12:       https://github.com/rime/rime-double-pinyin/archive/%{double_pinyin_commit}/rime-double-pinyin-%{double_pinyin_commit}.tar.gz#/double-pinyin.tar.gz
Source13:       https://github.com/rime/rime-emoji/archive/%{emoji_commit}/rime-emoji-%{emoji_commit}.tar.gz#/emoji.tar.gz
Source14:       https://github.com/rime/rime-ipa/archive/%{ipa_commit}/rime-ipa-%{ipa_commit}.tar.gz#/ipa.tar.gz
Source15:       https://github.com/rime/rime-jyutping/archive/%{jyutping_commit}/rime-jyutping-%{jyutping_commit}.tar.gz#/jyutping.tar.gz
Source16:       https://github.com/rime/rime-middle-chinese/archive/%{middle_chinese_commit}/rime-middle-chinese-%{middle_chinese_commit}.tar.gz#/middle-chinese.tar.gz
Source17:       https://github.com/rime/rime-pinyin-simp/archive/%{pinyin_simp_commit}/rime-pinyin-simp-%{pinyin_simp_commit}.tar.gz#/pinyin-simp.tar.gz
Source18:       https://github.com/rime/rime-scj/archive/%{scj_commit}/rime-scj-%{scj_commit}.tar.gz#/scj.tar.gz
Source19:       https://github.com/rime/rime-soutzoe/archive/%{soutzoe_commit}/rime-soutzoe-%{soutzoe_commit}.tar.gz#/soutzoe.tar.gz
Source20:       https://github.com/rime/rime-stenotype/archive/%{stenotype_commit}/rime-stenotype-%{stenotype_commit}.tar.gz#/stenotype.tar.gz
Source21:       https://github.com/rime/rime-wubi/archive/%{wubi_commit}/rime-wubi-%{wubi_commit}.tar.gz#/wubi.tar.gz
Source22:       https://github.com/rime/rime-wugniu/archive/%{wugniu_commit}/rime-wugniu-%{wugniu_commit}.tar.gz#/wugniu.tar.gz
# END generated schema sources

BuildArch:      noarch

BuildRequires:  bash
BuildRequires:  coreutils
BuildRequires:  diffutils
BuildRequires:  fdupes
BuildRequires:  findutils
BuildRequires:  grep
BuildRequires:  gzip
BuildRequires:  make
BuildRequires:  sed
BuildRequires:  tar

%description
Input schemas and supporting data assembled from the standard and extra
package collections maintained in the Rime project's Plum repository:
https://github.com/rime/plum


%prep
%autosetup -n plum-%{plum_commit}

# Stage schemas where Plum expects them.
mkdir -p package/rime
set -- %{schema_sources}
expected=$#
for archive in "$@"; do
    schema=$(basename "$archive" .tar.gz)
    tar xf "$archive" -C package \
        --strip-components=1 --one-top-level="rime/${schema}"
done

# Verify that every staged schema is nonempty.
found=$(find package/rime -mindepth 1 -maxdepth 1 -type d | wc -l)
if [ "$found" -ne "$expected" ]; then
    echo "ERROR: expected ${expected} schema dirs, found ${found}" >&2
    exit 1
fi
empty=$(find package/rime -mindepth 1 -maxdepth 1 -type d -empty | head -n1)
if [ -n "$empty" ]; then
    echo "ERROR: empty schema dir: $empty" >&2
    exit 1
fi


%build
# Use only the staged package tree.
export no_update=1
%make_build all OUTPUT="$PWD/output"


%install
%make_install OUTPUT="$PWD/output" PREFIX="%{_prefix}"

# ship each schema's license texts alongside the data
licdir=%{buildroot}%{_licensedir}/%{name}
mkdir -p "$licdir"
for d in package/rime/*/; do
    s=$(basename "$d")
    for f in "$d"LICENSE* "$d"COPYING*; do
        if [ -f "$f" ]; then
            cp -p "$f" "$licdir/${s}_$(basename "$f")"
        fi
    done
done

%fdupes %{buildroot}%{_datadir}/rime-data
%fdupes %{buildroot}%{_licensedir}/%{name}


%check
test -f %{buildroot}%{_datadir}/rime-data/default.yaml
test -f %{buildroot}%{_datadir}/rime-data/essay.txt
test -f %{buildroot}%{_datadir}/rime-data/luna_pinyin.schema.yaml


%files
%{_datadir}/rime-data/
%license %{_licensedir}/%{name}/*


%changelog
%autochangelog
