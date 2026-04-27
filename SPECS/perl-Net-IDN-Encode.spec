Name:           perl-Net-IDN-Encode
Version:        2.500
Release:        1%{?dist}
Summary:        Internationalizing Domain Names in Applications (IDNA)
Summary(ru):    Кодирование/декодирование IDN (IDNA)

License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Net-IDN-Encode
Source0:        https://cpan.metacpan.org/authors/id/C/CF/CFAERBER/Net-IDN-Encode-%{version}.tar.gz

# RU: Исправления, которые применяются при сборке.
# EN: Fixes applied during build.
# RU: Patch0 — генератор Unicode property совместимее с Perl (исторический фикс upstream).
# EN: Patch0 — makes Unicode property generator more Perl-friendly (historic upstream fix).
Patch0:         https://src.fedoraproject.org/rpms/perl-Net-IDN-Encode/raw/rawhide/f/Net-IDN-Encode-2.500-Make-generated-arrays-available-at-compile-time.patch
# RU: Patch1 — адаптация к более строгим версиям Perl/GCC (фикс предложен upstream).
# EN: Patch1 — adapt to stricter Perl/GCC versions (fix proposed upstream).
Patch1:         https://src.fedoraproject.org/rpms/perl-Net-IDN-Encode/raw/rawhide/f/Net-IDN-Encode-2.500-use_uvchr_to_utf8_flags_instead_of_uvuni_to_utf8_flags.patch

# RU: Мета-информация НАЙС.ОС (обязательные поля).
# EN: NiceOS metadata (mandatory fields).
Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

# RU: Фильтр perl-генераторов: убираем мусорные/ложные provides и requires.
# EN: Perl generator filter: drop noisy/false provides and requires.
%{?perl_default_filter}

BuildRequires:  coreutils
BuildRequires:  findutils
BuildRequires:  glibc-common
BuildRequires:  perl
BuildRequires:  perl(bytes)
BuildRequires:  perl(Carp)
BuildRequires:  perl(constant)
BuildRequires:  perl-devel
BuildRequires:  perl(Exporter)
BuildRequires:  perl(ExtUtils::CBuilder)
BuildRequires:  perl(integer)
BuildRequires:  perl(Module::Build)
BuildRequires:  perl(open)
BuildRequires:  perl(strict)
BuildRequires:  perl(Storable)
BuildRequires:  perl(Test::More)
BuildRequires:  perl(Test::NoWarnings)
BuildRequires:  perl(Unicode::Normalize)
BuildRequires:  perl(Unicode::UCD)
BuildRequires:  perl(utf8)
BuildRequires:  perl(warnings)
BuildRequires:  perl(XSLoader)

Requires:       perl(XSLoader)

%description
Net::IDN::Encode provides an easy-to-use interface for encoding and decoding
Internationalized Domain Names (IDNs) according to IDNA rules.

%description -l ru
Net::IDN::Encode предоставляет удобный интерфейс для кодирования и декодирования
интернационализированных доменных имён (IDN) по правилам IDNA. Используется для
корректной работы с доменами, содержащими не-ASCII символы.

%prep
%autosetup -p1 -n Net-IDN-Encode-%{version}

# RU: Убираем ошибочно выставленные права на выполнение у файлов библиотек/документации.
# EN: Drop mistakenly set executable bits on library/documentation files.
%{__chmod} -x lib/Net/IDN/Encode.pm \
             lib/Net/IDN/Standards.pod

# RU: Приводим LICENSE/README к UTF-8 (в исходнике бывают ISO-8859-1).
# EN: Convert LICENSE/README to UTF-8 (some upstream releases use ISO-8859-1).
for FILE in LICENSE README; do
  iconv -f ISO_8859-1 -t UTF8 "$FILE" > "$FILE".utf8
  %{__mv} -f "$FILE".utf8 "$FILE"
done

%build
# RU: Makefile.PL upstream некорректен — используем Build.PL (сохраняем семантику).
# EN: Upstream Makefile.PL is problematic — use Build.PL (keep semantics).
%{__perl} Build.PL installdirs=vendor optimize="%{optflags}"
./Build

%install
%{__rm} -rf %{buildroot}
./Build install destdir=%{buildroot} create_packlist=0

# RU: Удаляем пустые *.bs, если такие появились.
# EN: Remove empty *.bs files if any were generated.
find %{buildroot} -type f -name '*.bs' -size 0 -delete

%perl_process_packlist
%perl_gen_filelist
%{_fixperms} -c %{buildroot}

%check
# RU: Параллельный harness, аккуратно (сетевых тестов здесь нет).
# EN: Parallel harness, safely (no network tests here).
export HARNESS_OPTIONS=j$(%{__perl} -e 'if ($ARGV[0] =~ /.*-j([0-9][0-9]*).*/) {print $1} else {print 1}' -- '%{?_smp_mflags}')
./Build test

%files -f %{name}.files
%license LICENSE
%doc Changes eg README

%changelog
* Mon Jan 19 2026 NiceOS Team <niceos@ncsgp.ru> - 2.500-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
