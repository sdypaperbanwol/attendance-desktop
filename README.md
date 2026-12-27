# attendance-desktop · 반월 근태관리 (PC)

신대양제지반월㈜ 반월지원파트에서 쓰는 근태 조회·승인 도구의 PC 버전이다.
WorksAdmin(`worksadmin.dygroup.co.kr`)의 근태 데이터를 각자 로그인한 계정의 권한 범위 안에서 조회하고, 근태현황표·주별 근무시간·요청 승인 화면을 제공한다.
이 저장소에는 코드와 배포 파일만 있고, 근태 데이터나 비밀번호는 들어 있지 않다.

- 담당: 김성연 (반월지원파트)
- 화면 파일: `app4.html` / 프록시: `proxy4.py` (버전 4.1)

## 저장소 구성

| 파일 | 설명 |
|---|---|
| `app4.html` | 현재 PC 화면 (조회·승인·주별 근무시간·휴가 달력·교대 캘린더). 프록시가 실행할 때마다 GitHub에서 불러온다 |
| `app.html` | 예전 PC 화면. 예전 exe가 불러오므로 지우지 않는다 |
| `mobile.html` | 폰 앱이 실행할 때마다 불러오는 화면. 설치된 폰 앱이 쓰므로 지우지 않는다 |
| `proxy4.py` | 로컬 프록시 / 실행기 소스. exe로 빌드해서 쓴다 |
| `make_release.py` | 빌드한 exe의 SHA-256을 계산해 `version.json`을 만드는 스크립트 |
| `icon.ico` | exe 아이콘 (빌드할 때 `--icon`으로 지정) |
| `version.json` | 자동 업데이트가 읽는 최신 버전 정보 |
| `dist/banwol4_x64.exe`, `dist/banwol4_x86.exe` | 배포용 exe (64비트 / 32비트) |
| `apk/attendance.apk`, `apk/apk-version.json` | 폰 앱(APK)과 폰 앱이 읽는 최신 버전 정보. 빌드가 끝나면 자동으로 갱신된다 |
| `apk-src/` | 폰 앱의 껍데기(`www/index.html`)와 설정. 앱 번호(`__APK_BUILD`)가 여기 있다 |
| `.github/workflows/build-apk.yml` | 폰 앱(APK)을 만들고 `apk/`에 올리는 자동 빌드 |

## 동작 방식

```
직원 PC
 └─ banwol4_x64.exe 또는 banwol4_x86.exe (로컬 프록시)
      ├─ 앱 창을 Chrome/Edge --app= 으로 연다 (localhost:8830~8840)
      ├─ 화면(app4.html)을 GitHub raw에서 불러온다
      ├─ /api/* 요청을 WorksAdmin으로 전달한다
      ├─ /local/* 설정·레이아웃·PDF 저장 등 PC 안에서 처리한다
      └─ 켜진 뒤 약 8초 후 version.json을 확인해 새 exe가 있으면 받아 둔다 (다음 실행부터 적용)
```

- 창을 닫으면 프록시도 종료된다.
- GitHub raw 캐시 때문에 올린 파일이 반영되기까지 약 5분 걸린다.
- 설정은 exe 옆의 `banwol_attendance_config.json`, 시트 배치는 `banwol_sheet_layout.json`에 저장된다. 이 파일들은 PC마다 따로 있고 저장소에 올리지 않는다.

## 설치 (PC마다 한 번)

1. 윈도우 설정 → 시스템 → 정보에서 시스템 종류(64비트 / 32비트)를 확인한다.
2. 이 저장소의 `dist`에서 맞는 exe(`banwol4_x64.exe` 또는 `banwol4_x86.exe`)를 받는다.
3. 사용자가 쓸 수 있는 폴더(예: 바탕화면, `C:\반월근태`)에 둔다. `C:\Program Files` 같은 곳은 업데이트가 실패할 수 있다.
4. 더블클릭한다. 처음에는 Windows 경고가 뜨는데 `자세히` → `실행`을 누른다. 서명이 없는 exe라서 PC마다 한 번 나온다.
5. 예전 exe의 `banwol_attendance_config.json`을 같은 폴더에 복사하면 즐겨찾기 등 설정이 이어진다.

## 업데이트하는 방법

### 화면(html)만 바꿀 때
`app4.html`을 같은 이름으로 올린다(Add file → Upload files → Commit changes). 약 5분 뒤 다음 실행부터 반영된다. exe는 건드리지 않는다.

### 프록시(proxy4.py)를 바꿀 때
1. `proxy4.py`의 `PROXY_VERSION`을 올린다 (예: `4.1` → `4.2`).
2. exe 2개를 빌드한다 (아래 빌드 방법).
3. 빌드한 exe 2개를 한 폴더에 두고 `python make_release.py 4.2 banwol4_x64.exe banwol4_x86.exe`를 실행해 `version.json`을 만든다.
4. 올리는 순서를 지킨다.
   1. `dist/`의 exe 2개를 먼저 올린다 (같은 이름이면 덮어쓴다).
   2. 그다음 `version.json`과 `proxy4.py`를 저장소 맨 위에 올린다.
5. exe보다 `version.json`을 먼저 올리면 PC가 아직 없는 파일을 받으려다 실패한다.
6. 각 PC는 켜질 때 새 버전을 확인해 받고, 그다음 실행부터 새 프록시를 쓴다.

창 제목은 `app4.html`의 `<title>`이 정한다. `proxy4.py`의 `WINDOW_TITLE`은 이미 열린 창을 찾는 데 쓰므로 둘을 같은 문구로 유지한다.

## 빌드 방법 (exe 만들기)

Windows 7에서도 돌려야 하므로 Python 3.8(64비트와 32비트 둘 다)로 빌드한다. Python 3.11 이상으로 만든 exe는 Windows 7에서 켜지지 않는다.

1. python.org에서 Python 3.8.10을 64비트·32비트로 각각 설치한다. 기본 경로는 `%LOCALAPPDATA%\Programs\Python\Python38` 과 `...\Python38-32` 이다.
2. 이 저장소의 `proxy4.py`, `make_release.py`, `icon.ico`를 한 폴더(`build`)에 둔다.
3. 각 Python에 패키지를 설치한다.

```
%LOCALAPPDATA%\Programs\Python\Python38\python.exe -m pip install pyinstaller openpyxl certifi
%LOCALAPPDATA%\Programs\Python\Python38-32\python.exe -m pip install pyinstaller openpyxl certifi
```

4. 두 exe를 빌드한다. `--windowed`는 검은 창을 없애는 옵션이고, 실행이 안 될 때 원인을 보려면 잠시 빼고 빌드한다.

```
%LOCALAPPDATA%\Programs\Python\Python38\python.exe -m PyInstaller --onefile --windowed --icon icon.ico --name banwol4_x64 proxy4.py
%LOCALAPPDATA%\Programs\Python\Python38-32\python.exe -m PyInstaller --onefile --windowed --icon icon.ico --name banwol4_x86 proxy4.py
```

5. `dist` 폴더에 생긴 exe 2개를 빌드 폴더로 옮긴 뒤 `make_release.py`를 실행한다.
6. 같은 이름의 exe가 실행 중이면 빌드가 `액세스가 거부되었습니다`로 실패한다. 먼저 프로그램을 끝낸다.
7. 빌드 후 `banwol4_x64.exe --selftest r.txt`를 실행하고 `r.txt`에 `BANWOL_OK <버전> <64|32>`가 나오는지 확인한다.

## 폰 앱(APK)

폰 앱은 껍데기만 설치되고, 실제 화면은 실행할 때마다 이 저장소의 `mobile.html`을 불러온다. 그래서 화면을 고칠 때는 `mobile.html`만 push하면 된다(앱을 다시 설치할 필요가 없다).

### 앱 자체를 새로 만들 때
껍데기(`apk-src/`)를 바꿨거나 앱 구성을 바꿔야 할 때만 한다.

1. `apk-src/www/index.html`의 `window.__APK_BUILD` 번호를 1 올린다.
2. push한다. Actions의 "APK 만들기"가 자동으로 돌아가고, 끝나면 `apk/attendance.apk`와 `apk/apk-version.json`을 알아서 갱신한다.
3. 폰 앱을 껐다 켜면 "앱 새 버전이 있습니다" 창이 뜬다. 업데이트를 누르고, 받은 파일을 열어 설치한다. 기존 앱 위에 덮어써지므로 즐겨찾기·설정은 그대로 남는다.
4. 수동으로 돌려야 하면 Actions → APK 만들기 → Run workflow.

### 서명 키
- 서명 키는 저장소 비밀값 `APK_KEYSTORE_BASE64`에 들어 있다(Settings → Secrets and variables → Actions → Repository secrets). 한 번 넣으면 다시 읽을 수 없다.
- 키 값은 오프라인에 따로 백업한다. 잃어버리면 모든 폰에서 앱을 지우고 다시 설치해야 한다.
- 빌드는 마지막에 APK의 서명 지문이 이 키와 같은지 확인하고, 다르면 실패한다.
- 키를 새로 만들어서 쓰면 기존 폰에서는 업데이트가 안 되고 앱을 지우고 다시 깔아야 한다. 키 값을 빌드 로그에 찍는 방식은 쓰지 않는다.

### 설치와 업데이트
- 처음 설치: 폰 브라우저에서 `https://raw.githubusercontent.com/sdypaperbanwol/attendance-desktop/main/apk/attendance.apk`를 받아 설치한다. "알 수 없는 앱 설치" 허용이 필요하다.
- 구글 플레이를 거치지 않는 앱이라 설치할 때마다 안드로이드가 경고를 띄운다. 이 경고는 없앨 수 없다.
- 폰에서 설정을 열면 맨 아래에 `APK <번호>`가 보인다.
- 앱 안에서 권한 없는 계정이 수정·승인 버튼을 쓰는 일은 서버가 막는다. 설정 화면의 체크는 권한이 있는 사람이 쓸지 말지 정하는 스위치일 뿐이다.

## 자동 업데이트 시험

실제 GitHub에 올리기 전에 PC 안에서 시험하려면 exe 옆에 `banwol_update4.json`을 만든다.

```
{"manifest": "file:///C:/test/version.json"}
```

화면 주소를 바꿔서 시험하려면 `{"url": "https://.../app4.html"}`을 넣는다. 시험이 끝나면 이 파일을 지운다.
업데이트에 실패한 버전은 `banwol_update_skip.json`에 기록되어 같은 버전을 다시 받지 않는다.

## 보안

- 근태 데이터는 WorksAdmin 로그인 후에만 볼 수 있고, 각 계정의 권한 범위를 넘지 않는다.
- 이 저장소는 공개 저장소이므로 비밀번호·토큰·키를 올리지 않는다.
- 이 저장소에 쓸 수 있는 사람은 모든 PC에 파일을 배포할 수 있다. GitHub 계정에 2단계 인증(인증 앱 또는 패스키)을 켜고, 복구 코드는 오프라인에 보관한다. 쓰기 권한이 있는 앱은 이 저장소 하나로 제한한다.
- exe의 SHA-256 확인은 파일 손상을 막는 용도이며, 저장소 접근 권한이 있는 사람이 올리는 파일을 막지는 못한다.
- WorksAdmin은 공식 API를 제공하지 않으므로 이 도구는 웹 화면이 쓰는 주소를 그대로 호출한다. 업체가 주소나 방식을 바꾸면 도구가 동작하지 않을 수 있다. 문제가 생기면 먼저 WorksAdmin 본 화면이 정상인지 확인한다.

## 아직 확인하지 못한 것

- Windows 7과 32비트 PC에서 실제로 켜지고 업데이트되는지
- 직원 PC 방화벽에서 GitHub 접속이 허용되는지
- 빌드를 GitHub Actions로 자동화하는 방법 (아직 만들지 않았다)

## 변경 이력

- 4.1 (2026-12-27): 창 제목에서 `(주간 근무 시험판)` 제거. 헤더의 빌드 날짜 표시 제거. 자동 업데이트 시험 완료 (x64·x86)
- 4.0 (2026-12-27): 자동 업데이트 기능 추가, exe 아이콘 지정
