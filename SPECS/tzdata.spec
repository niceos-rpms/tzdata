Name:           tzdata
Version:        2025b
Release:        1%{?dist}
Summary:        Time zone data
Summary(ru):    Данные часовых поясов
License:        Public Domain
URL:            https://www.iana.org/time-zones
Source0:        https://data.iana.org/time-zones/releases/tzdata%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

%global blddir  %{name}-%{version}

%description
Time zone and daylight saving time data for Unix-like systems. Includes zone
rules, historical changes, and leap second information used by system tools.

%description -l ru
Данные о часовых поясах для Unix-подобных систем. Включает правила и историю
изменений часовых поясов, переходы на летнее/стандартное время, а также данные
о високосных секундах, используемые системными утилитами.

%prep
rm -rf %{blddir}
%{__install} -vdm 755 %{blddir}
cd %{blddir}
tar xf %{SOURCE0} --no-same-owner

%build
# RU: Секция сборки не используется, так как устанавливаются только данные.
# EN: No build section is used because only data files are installed.

%install
cd %{blddir}

ZONEINFO=%{buildroot}%{_datadir}/zoneinfo
%{__install} -vdm 755 $ZONEINFO/{posix,right}

for tz in etcetera southamerica northamerica europe africa antarctica asia australasia backward; do
    zic -L /dev/null  -d $ZONEINFO        -y "sh yearistype.sh" ${tz}
    zic -L /dev/null  -d $ZONEINFO/posix  -y "sh yearistype.sh" ${tz}
    zic -L leapseconds -d $ZONEINFO/right -y "sh yearistype.sh" ${tz}
done

cp -v zone.tab iso3166.tab zone1970.tab leap-seconds.list $ZONEINFO
zic -d $ZONEINFO -p Europe/Moscow

%{__install} -vdm 755 %{buildroot}%{_sysconfdir}
ln -svf %{_datadir}/zoneinfo/Europe/Moscow %{buildroot}%{_sysconfdir}/localtime

%files
%config(noreplace) %{_sysconfdir}/localtime
%{_datadir}/zoneinfo

%changelog
* Tue Jan 07 2025 NiceOS Team <niceos@ncsgp.ru> - 2025b-1
- Initial build for NICE OS
  Первая сборка для НАЙС.ОС
