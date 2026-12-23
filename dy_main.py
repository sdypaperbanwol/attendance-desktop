"""
반월 근태관리 데스크톱 (v4.13)
신대양제지반월(주) 인사지원팀

v4.13 수정사항:
- 요청관리 "보기": 기본 '내 관심 목록'(즐겨찾기한 조회범위 전체 + 마스터 목록에 담은 사람들의 요청, 둘 다 비면 현재 조회범위).
  '현재 조회범위만'으로 바꾸면 예전처럼 표시. 위쪽 미승인 요청 수도 같은 기준. 더블클릭하면 그 요청이 속한 조회범위로 맞춰 이동.
- 마스터 목록 추가: 위쪽 "마스터 목록" 버튼 → 부서와 상관없이 이름·사번으로 검색해 담은 사람들을 한 표에서 보고
  수정출퇴근·연장·내용 입력/저장 (부서확인·결재란은 없음). 목록과 순서는 로그인 사번별로 json(master_lists)에 저장.
  근태현황표와 같은 양식(양쪽 2칸)으로 표시, 비콘 확인 기준도 같음(문제 있는 쪽은 빨간 글씨, 마우스를 올리면 이유).
  '자리 편집'으로 이름을 끌어서 왼쪽/오른쪽 칸 아무 자리(빈 줄 포함)에 놓고 '자리 확정'으로 저장 (json master_layouts).

v4.12 수정사항:
- 비콘 표시 기준 변경(비콘은 참고, 수정출퇴근이 기준): 음영을 없애고 문제 쪽 비콘 글씨를 빨간 굵은 글씨로 표시(안 찍은 쪽은 빨간 --:--)
  · 출근: 비콘이 수정출근보다 20분 넘게 늦거나, 수정출근+20분이 지났는데 비콘이 없으면 표시 (일찍 찍은 건 정상)
  · 퇴근: 비콘이 수정퇴근보다 20분 넘게 이르거나(조퇴), 수정퇴근 정각이 지났는데 비콘이 없으면 표시 (늦게 찍은 건 정상)

v4.11 수정사항:
- 주황 테두리(✎): 부서장(부장급 이상)이 마지막으로 부서확인을 누른 뒤에 수정출퇴근·연장·내용이 바뀐 행에만 표시.
  담당(반장 등)이 누른 확인은 기준이 아님. 비콘 출퇴근 기록 변경은 더 이상 표시하지 않음(요청관리에서 확인)
- 비콘 음영(연한 보라): 수정출근/수정퇴근 시각 ±20분 안에 비콘이 없거나(시각+20분이 지났는데 안 찍음) 20분을 넘게 차이 나는 쪽.
  아직 시각(+20분)이 안 됐으면 표시 안 함. 수정시간이 없는 사람은 지난 날짜에 한쪽 비콘만 있을 때 빠진 쪽을 음영
- 비콘 출퇴근 글씨 한 단계 키움
- 조회범위 즐겨찾기(★): 별 버튼으로 등록, 목록 맨 위에 표시, 로그인 설정 파일(json)에 저장
- 로그인 설정 파일은 저장할 때 기존 항목을 보존(즐겨찾기가 로그인 때 지워지지 않게)

v4.10 수정사항:
- 자리 저장 파일(banwol_sheet_layout.json)과 로그인 설정 파일을 exe가 있는 폴더에 저장 (한 파일형 exe는 실행할 때마다
  임시폴더에서 돌고 종료하면 지워져서, 예전에는 저장한 자리·로그인 정보가 다음 실행 때 사라졌음).
  exe 폴더에 쓸 수 없으면 %APPDATA%\반월근태관리 폴더를 대신 사용. 예전 위치에 파일이 있으면 한 번 복사해 옴

v4.9 수정사항:
- 연장·내용 칸에 값을 입력한 뒤 엔터 없이 다른 칸/빈 공간을 클릭하거나 다른 버튼(변경사항 저장, PDF 저장, 조회 등)을
  눌러도 입력값이 반영됨 (기존에는 클릭하면 입력창이 반영 없이 닫혀 값이 사라졌음). 엔터=반영, Esc=취소는 그대로

v4.8 수정사항:
- "인쇄" 버튼 → "PDF 저장" 으로 변경. 같은 양식(A4 세로 1장)을 PC의 엣지/크롬을 화면 없이 돌려 PDF 파일로 바로 저장
  (저장 위치는 파일 저장 창에서 선택, 저장 후 PDF를 열어줌). 엣지/크롬을 못 찾거나 변환에 실패하면
  예전처럼 브라우저 인쇄 창으로 열어줌 ("PDF로 저장" 선택). 종이 서명용 출력은 저장된 PDF를 열어서 인쇄.

v4.7 수정사항:
- "엑셀 저장" 버튼 제거 (수정 가능한 파일이 돌아다니는 것 방지. 보관이 필요하면 인쇄 창에서 "PDF로 저장")
  상단 버튼: [자리 편집↔자리 확정] [인쇄] / [변경사항 저장]
- 양식 하단 문구 3줄: 교대근무 확인 / "근무시간은 인정(조정)시간 기준이며 실제 출퇴근 기록보다 우선합니다" /
  "위 자료는 WorksAdmin 데이터를 출력한 것이며, 원본은 WorksAdmin에 있습니다" (인쇄할 때는 끝에 출력 일시·출력자 자동 표기)

v4.6 수정사항:
- 본인확인 안 한 사람(출퇴근/수정시간은 있는데 본인확인 없음, 지난 날짜만)은 서명 칸을 붉은 음영 + "미확인"으로 표시.
  "부서 확인" 누를 때 그런 사람이 있으면 "그래도 진행하시겠습니까?"를 한 번 더 물어봄 (서버는 막지 않음)
- 부서확인 이후 비콘 출퇴근 기록이 바뀐 행도 "확인 이후 수정" 표시에 포함. 마우스를 올리면 출근/퇴근 전→후 값, 변경자, 사유 표시
  (/api/attendances 한 번 + 변경된 건만 /api/attendances/{id}/change-history, 권한이 없으면 조용히 건너뜀)

v4.5 수정사항:
- 근태현황표 위쪽 3줄(대상 n명 / 상태 배너 / 부서 확인 버튼)을 한 줄로 합침. 정상일 때는 상태 글자 없음(이상 있을 때만 표시)
- 표가 오른쪽 요청 목록과 같은 높이에서 시작하도록 위 카드·안내 줄 높이를 맞춤
- 조회하면 표가 맨 위부터 보이도록 스크롤 초기화

v4.4 수정사항:
- "인쇄"는 엑셀을 거치지 않고, 같은 모양의 HTML 페이지를 브라우저(크롬/엣지)로 열어 인쇄 창을 바로 띄움 (A4 세로 1장에 자동 맞춤)
  "엑셀 저장"은 그대로 엑셀 파일 저장

v4.3 수정사항:
- 부서확인 이후에 수정출퇴근/연장/내용이 바뀐 행을 표시 (수정 시각 adjusted_at > 마지막 부서확인 시각).
  이름 칸에 ✎, 시간·연장·내용 칸에 주황 테두리, 마우스를 올리면 "누가 언제 수정" 안내, 위 배너에 건수. 엑셀/인쇄에는 표시 안 함
  (비콘 출퇴근 기록 수정은 report에 수정 시각이 없어 표시하지 않음 — WorksAdmin 출퇴근 기록 화면에서 확인)

v4.2 수정사항:
- 결재란: 부서확인 누른 사람을 자동 표시. 담당(근태표 명단 안 + 직급에 "(생산)") 여러 줄 / 부장급 이상은 부서장 1명 /
  그 사이 직급은 헤더 없는 중간 칸(있는 날만 3칸). 직급은 WorksAdmin 사용자 API로 조회
- "부서 확인 완료 (n/n)" 글자와 이력 리스트 제거, 부서 확인 버튼은 표 위(결재란 위쪽)로 이동
- 상단 버튼: [자리 편집↔자리 확정] [엑셀 저장] / [변경사항 저장] [인쇄]. "여러 파트 엑셀", "기본값으로", "취소" 제거
- 인쇄: 임시 엑셀(A4 1장)을 만들어 Windows 기본 프린터로 바로 보냄

v4.1 수정사항 (자리 편집 방식):
- 이름을 끌어다 놓을 때 1:1 교환이 아니라 "끼워 넣기": 빈 줄이면 그 줄에 들어가고, 사람이 있는 줄이면
  그 자리에 끼워 넣고 아래 사람들이 한 칸씩 밀림(빈 줄을 만나면 거기서 멈춤). 원래 있던 줄은 빈 줄로 남음
- Ctrl 키를 누른 채로 놓으면 기존처럼 서로 교환

v4.0 수정사항 (자리 확정, 수정출퇴근 입력 규칙):
- 근태현황표 "자리 편집 → 자리 확정": 이름을 끌어서(조 사이 이동 포함) 자리를 정하고 확정하면,
  banwol_sheet_layout.json에 파트별로 저장되어 다시 수정하기 전까지 서버 그룹과 상관없이
  (연차 등 "휴가" 그룹이어도) 그 자리에 계속 표시됨. 확정 전에는 서버 그룹대로 표시.
- 확정 후 새로 생긴 인원/조로 읽히지 않는 그룹(휴가 등) 인원은 맨 아래 "미배치"에 표시 (엑셀에도 포함)
- 확정한 자리의 조와 서버의 조가 다른 사람은 이름 옆에 ⚠ 표시
- 수정출근/수정퇴근은 둘 다 HHMM으로 입력하거나 둘 다 비워야 확인됨 (WorksAdmin 저장 조건과 동일)
- 연장/내용은 단독 입력 가능 (기존 그대로)

v3.9 수정사항 (근태현황표를 일일 근태보고서 자리로):
- 왼쪽 "일일 근태보고서"의 주간/A~D조 표 → "○○파트 근태 현황" 출력 양식으로 교체 (별도 창/버튼 제거)
- 주간은 A~D조 위로, 주간 인원은 전부 왼쪽 칸에 채움
- 근무시간 칸: 위=수정출퇴근(크게), 아래=비콘(작게, 비콘은 수정 불가)
- 서명 칸 = 본인확인 칸 ("✔ 확인" 표시, 화면·엑셀 동일)
- 이름을 끌어서 같은 조 안에서 자리 이동 → banwol_sheet_layout.json에 파트별로 자동 저장
  ("자리 초기화" 버튼으로 WorksAdmin 기본 순서 복귀. 이 파일은 이 PC에만 저장되며 로그인 정보 파일과 별개)
- 요청관리: 1건을 두 줄 카드로 바꿔 가로 폭을 줄임

v3.8 수정사항 (근태현황표):
- 상단의 "근태현황표" 버튼 → "○○파트 근태 현황" 출력 양식 모양의 창이 열림
  (A/B조, C/D조 칸, 결재란, 하단 문구. 주간(일근) 인원이 있으면 아래에 같이 표시)
- 근무시간 칸은 두 줄: 위=비콘 출퇴근, 아래=수정출퇴근
- 근무시간/연장/내용 칸을 클릭해서 바로 수정 → "변경사항 저장"으로 WorksAdmin에 반영
  (휴가자는 해당 사람 줄의 "내용" 칸에 직접 입력)
- "엑셀 출력"(현재 파트) / "여러 파트 엑셀"(파트별 시트) — A4 세로 인쇄용, openpyxl 필요
- WorksAdmin이 수정 가능 기간(1~2주)이 지난 날짜의 저장을 거절하면 서버 메시지를 그대로 보여줌
  (정확한 일수를 알면 EDIT_LIMIT_DAYS 상수로 화면에서 미리 잠글 수 있음)

v3.7 수정사항 (요청관리 "취소" 상태):
- 서버(WorksAdmin)에서 취소된 요청은 status 값이 "CANCELLED"인데, 이 프로그램은 승인/거절만
  구분하고 나머지를 전부 "대기"로 보여주던 문제 수정 → "취소" 상태를 새로 추가
- 상태 드롭다운에 "취소" 추가, 목록에 회색으로 표시
- 취소된 요청은 "미승인 요청 N건" 숫자에서 제외, 승인/거절 버튼도 눌리지 않음

v3.6 수정사항 (교대 캘린더, v3.5의 정렬/구분선 버그 수정):
- v3.5에서 썼던 Text 탭 정지의 "center" 옵션이 줄 맨 앞 칸에서 어긋나는 Tk 특성 때문에
  날짜/요일이 중앙이 아니라 오른쪽으로 쏠려 보이던 문제 발견 → center 탭 정지를 완전히
  버리고, 모든 칸을 font.measure로 측정한 공백 패딩으로 직접 가운데(공휴일만 왼쪽) 정렬함
- 칸 사이 구분선 폭을 패딩 계산에서 빼먹어서 칸마다 조금씩 밀리며 "오늘로 이동" 시 요일 칸이
  경계선을 넘어가던 문제 수정 (구분선 폭까지 정확히 뺀 폭으로 패딩 계산)
- 칸 사이 구분선을 "│" 글자(폰트에 따라 거의 안 보임)에서 공백+배경색 칠로 바꿔 확실히 보이게
  하고, 매 줄 밑줄(가로 구분선)을 추가해 공휴일/기념일 칸까지 포함한 표 모양의 가로세로 구분선을 만듦
- 날짜 칸 폭을 넓혀(130→150) "오늘" 표시(📍) 붙어도 칸을 넘치지 않게 함

v3.5 수정사항 (교대 캘린더):
- 열 순서를 날짜 / 요일 / A~D조 / 공휴일·기념일 순으로 변경 (공휴일이 맨 오른쪽으로 이동)
- A~D조 배경색이 글자 주변만 칠해지던 것을, font.measure로 실제 렌더 폭을 재서 공백을
  채워넣는 방식으로 칸 전체 폭을 배경색으로 채우도록 변경 (badge 느낌)

v3.4 수정사항:
- 교대 캘린더가 날짜마다 Label 위젯을 7개씩(2500개+) 만드는 방식이라 열고 닫고 스크롤할 때
  느려지던 문제 수정 → Text 위젯 1개 + 실제 탭 정지(픽셀 기준)로 재작성, 훨씬 가벼워짐
- 공휴일/기념일 칸 폭 넓힘, 창 크기를 전체 칸 폭에 맞춰서 D조 뒤에 불필요한 여백이 안 남게 함

v3.3 수정사항:
- 교대 캘린더가 Text위젯+공백패딩 방식이라 한글/영문 폰트 폭이 달라서 줄마다 정렬이
  완전히 깨지던 문제 수정 → 각 셀을 독립 Label로 만들어 grid에 배치하는 방식으로 전면 재작성
  (오늘 위치로 스크롤은 Canvas 기준 좌표 계산으로 변경)

v3.2 추가사항:
- "교대 캘린더" 기능 추가 (메인 화면 헤더, 로그아웃 왼쪽 버튼) — server.js의 교대근무 캘린더 이식
  · A~D조 20일 주기 패턴(조/야/석/주휴/유급휴무)은 순수 날짜 계산이라 외부 API 불필요
  · 공휴일/기념일은 WorksAdmin 자체 API(/api/settings/holidays?year=)에서 가져옴 (이미 로그인한
    세션 그대로 사용, 별도 공공API 키 불필요 → 유지보수 거의 안 들어감)
  · 연도 이동(◀▶), "오늘로 이동" 지원. server.js에 있던 2개조 건강검진 조합/엑셀 다운로드는 제외

v3.1 수정사항:
- 요청관리 "처리자" 열이 항상 "-"로 비어있던 버그 수정 (API 필드명이 processor_name/admin_name이
  아니라 processed_by_name이었음 — F12 실제 응답 기준)
- "부서 확인 완료" 옆 "이력" 팝업 버튼 제거 (아래 상시 표시되는 이력 리스트랑 내용이 완전히 중복)

v3.0 수정사항:
- 일일 근태보고서(좌측)의 "검색" 입력창 제거 → 그 자리에 "조회범위" 드롭다운 + "조회" 버튼 배치
  (조회범위로 인원을 좁혀서 보는 경우가 대부분이라 이름 검색은 불필요하다는 피드백 반영)
- 좌/우 패널에 조회범위가 각각 따로 있어서 헷갈리던 문제 수정: 왼쪽(일일 근태보고서)에서
  조회범위를 바꾸면 오른쪽(요청관리)도 자동으로 같은 범위로 맞춰짐. 오른쪽은 이제 읽기 전용으로
  현재 범위만 표시 (요청관리의 날짜범위/유형/상태/검색 필터는 그대로 독립적으로 유지됨)

v2.9 수정사항 (F12로 실제 확인):
- 거절 API 필드명 수정: "reason" → "reject_reason" (실제 요청 캡처로 확인됨)
- 요청목록 API를 추정 3후보 중 하나씩 시도하던 방식에서 확인된 "/api/requests" 단일 호출로 변경
- 요청목록 페이지네이션 추가 (기존엔 size=20 고정이라 전체 중 20건만 가져오고 나머지는
  누락되고 있었음 — 실제 테스트에서 total:118인데 20개만 받던 문제)

v2.8 수정사항:
- 거절 시 사유 입력을 필수로 받도록 변경 (실제 사이트에서 거절은 사유 필수, 승인은 불필요 확인됨)

v2.7 수정사항:
- 로그인 직후 /api/system/users/{id}를 호출해 진짜 권한(real_role: MANAGER/DEPT_MANAGER/
  DEPT_VIEWER/EMPLOYEE)을 받아오도록 변경 (기존엔 login 응답의 role이 항상 "MANAGER"로
  고정되어 있어 권한 구분이 불가능했음 — F12로 직접 확인)
- 수정 권한(조정시간/연장/내용)과 승인·부서확인 권한을 분리:
  · MANAGER/DEPT_MANAGER/DEPT_VIEWER → 수정 가능
  · MANAGER/DEPT_MANAGER만 → 부서확인 + 승인/거절 가능 (DEPT_VIEWER는 실제 웹 화면에서도 비활성화됨)
  · EMPLOYEE/조회 실패 → 둘 다 불가
- 요청관리 승인/거절 버튼에 위 권한 체크 반영 (기존엔 로그인만 되면 누구나 가능했음)
- 일일 근태보고서 "부서 확인" 버튼도 권한 없으면 비활성화

v2.6 수정사항:
- 요청관리 패널 마우스 휠 스크롤이 검색/새로고침할 때마다 중복 바인딩되어 점점 빨라지던 버그 수정

v2.2 UI 개선사항:
- 전반적인 UI 톤앤매너 개선 (화이트 카드, 소프트 그레이 배경, 헤더/배지/테이블 스타일 정리)
- 날짜 선택 버튼의 시스템 기본 이모지(📅) 대신 깔끔한 미니 달력 아이콘(Canvas) 적용
- 좌측/우측 상단 툴바를 grid()로 배치하여 '시작일 / 유형', '조회일자 / 검색' 등 왼쪽 기준선 정렬
- 우측 요청관리의 부서(파트) 드롭다운이 과도하게 길어지던 문제 수정 (고정 적정 폭 적용)
- 좌측 일일 근태보고서 패널(주간, A~D조)의 세로 높이를 실제 조회 인원 수에 맞춰 동적으로 조절
  (인원이 없는 조는 자동으로 1줄 축소, 인원이 있으면 최대 12줄까지 딱 맞게 표시)
"""

import calendar
import json
import os
from pathlib import Path
import re
import sys
import threading
from datetime import datetime, timedelta, date, timezone

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import tkinter.font as tkfont

import requests

try:
    import sv_ttk
    HAS_SV_TTK = True
except ImportError:
    HAS_SV_TTK = False

try:
    from PIL import Image, ImageTk
    HAS_PIL = True
except ImportError:
    HAS_PIL = False

try:
    from tkcalendar import DateEntry
    HAS_TKCALENDAR = True
except ImportError:
    HAS_TKCALENDAR = False


APP_TITLE = "반월 근태관리 데스크톱"
APP_VERSION = "v4.13"
APP_ORG = "신대양제지반월(주) 인사지원팀"

BASE_URL = "https://worksadmin.dygroup.co.kr"
USERS_ROOT_DEPT_ID = "6932"  # 직급 조회용 사용자 목록의 최상위 부서(전체 하위 포함)
CONFIG_FILE = "banwol_attendance_config.json"
KST = timezone(timedelta(hours=9))

FIXED_DEPARTMENT_ID = None  # 예: "7418" (반월 공무파트)

# ── 교대근무 캘린더 (server.js와 동일한 20일 주기 패턴, 외부 API 없이 순수 날짜 계산) ──
SHIFT_CYCLE = ["조", "조", "조", "조", "조", "주휴", "유급휴무",
               "야", "야", "야", "야", "야", "주휴",
               "석", "석", "석", "석", "석", "주휴", "유급휴무"]
SHIFT_CYCLE_REF_DATE = date(2026, 1, 19)
SHIFT_TEAM_OFFSET = {"A": 0, "B": 15, "C": 10, "D": 5}


def get_shift_label(target_date: date, team: str) -> str:
    diff_days = (target_date - SHIFT_CYCLE_REF_DATE).days
    offset = SHIFT_TEAM_OFFSET.get(team, 0)
    idx = (diff_days + offset) % 20
    return SHIFT_CYCLE[idx]

# ── 컬러 팔레트 ──────────────────────────────────────────────────────────
BG_APP = "#f4f6f9"
BG_CARD = "#ffffff"
BG_SUBTLE = "#f8fafc"
BORDER_COLOR = "#e2e8f0"
TEXT_PRIMARY = "#0f172a"
TEXT_SECONDARY = "#475569"
TEXT_MUTED = "#64748b"
ACCENT_BLUE = "#2563eb"
ACCENT_BLUE_DARK = "#1d4ed8"
ACCENT_BLUE_BG = "#eff6ff"

TIME_HHMM_RE = re.compile(r"^([01]\d|2[0-3])([0-5]\d)$")
TIME_HHMM_COLON_RE = re.compile(r"^([01]\d|2[0-3]):([0-5]\d)$")

STATUS_LABELS = {
    "NORMAL": "정상",
    "SCHEDULED": "예정",
    "LATE": "지각",
    "EARLY_LEAVE": "조퇴",
    "ABSENT": "결근",
    "WORKING": "근무중",
    "IN_PROGRESS": "근무중",
    "ONGOING": "근무중",
    "DONE": "완료",
    "COMPLETED": "완료",
    "PENDING": "대기",
}

STATUS_COLORS = {
    "정상": "#15803d",
    "예정": "#64748b",
    "지각": "#b45309",
    "조퇴": "#b45309",
    "결근": "#b91c1c",
    "근무중": "#1d4ed8",
    "완료": "#15803d",
    "대기": "#a16207",
}

REQUEST_STATUS_COLORS = {
    "대기": "#a16207",
    "승인": "#15803d",
    "거절": "#b91c1c",
    "취소": "#6b7280",
}

REQUEST_TYPE_LABELS = {
    "ATTENDANCE_CHANGE": "출퇴근 변경",
    "ATTENDANCE_MODIFY": "근태 수정",
    "MISSED_CHECK": "출퇴근 누락",
    "OVERTIME": "연장근로",
    "LEAVE": "휴가/반차",
    "BUSINESS_TRIP": "출장",
    "SCHEDULE_CHANGE": "일정 변경",
    "SCHEDULE_REGISTER": "일정 등록",
}

REQUEST_TYPE_BUCKETS = {
    "출퇴근 변경": "출퇴근 변경",
    "근태 수정": "출퇴근 변경",
    "출퇴근 누락": "출퇴근 변경",
    "일정 등록": "일정 등록/변경",
    "일정 변경": "일정 등록/변경",
    "연장근로": "일정 등록/변경",
    "휴가/반차": "휴가 신청",
}


def classify_request_type_bucket(label: str) -> str:
    return REQUEST_TYPE_BUCKETS.get(label, "기타")


def _exe_dir() -> str:
    """저장 파일 기준 폴더: exe로 묶였으면 exe가 있는 폴더, 아니면 이 .py가 있는 폴더"""
    if getattr(sys, "frozen", False):
        return os.path.dirname(os.path.abspath(sys.executable))
    return os.path.dirname(os.path.abspath(__file__))


def _appdata_dir() -> str:
    base = os.environ.get("APPDATA") or os.path.expanduser("~")
    return os.path.join(base, "반월근태관리")


def _dir_writable(d: str) -> bool:
    try:
        os.makedirs(d, exist_ok=True)
        probe = os.path.join(d, ".write_test")
        with open(probe, "w") as f:
            f.write("1")
        os.remove(probe)
        return True
    except Exception:
        return False


def data_file_path(filename: str) -> str:
    """설정·자리 저장 파일 경로. exe 폴더가 우선, 쓸 수 없으면 %APPDATA%. 예전 위치(.py 폴더/임시폴더)에만
    파일이 있으면 새 위치로 한 번 복사"""
    d = _exe_dir()
    if not _dir_writable(d):
        d = _appdata_dir()
        _dir_writable(d)
    path = os.path.join(d, filename)
    if not os.path.exists(path):
        for old_dir in {os.path.dirname(os.path.abspath(__file__)), _appdata_dir()}:
            old = os.path.join(old_dir, filename)
            if os.path.abspath(old) != os.path.abspath(path) and os.path.exists(old):
                try:
                    import shutil
                    shutil.copyfile(old, path)
                except Exception:
                    pass
                break
    return path


def resource_path(filename: str) -> str:
    base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, filename)


def load_local_config() -> dict:
    path = data_file_path(CONFIG_FILE)
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f) or {}
    except Exception:
        return {}


def save_local_config(data: dict):
    path = data_file_path(CONFIG_FILE)
    try:
        merged = load_local_config()
        merged.update(data)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(merged, f, ensure_ascii=False, indent=2)
    except Exception:
        pass


# 실제 권한은 /api/system/users/{id}가 주는 real_role 값으로 판단한다 (login 응답의 role은
# 모든 계정이 "MANAGER"로 고정되어 있어 쓸 수 없음 — F12로 직접 확인된 내용, 2026-12-21).
# 실제 화면 테스트 결과(스크린샷 기준):
#   - MANAGER(사업장관리자) / DEPT_MANAGER(부서관리자): 수정 + 부서확인 + 승인/거절 전부 가능
#   - DEPT_VIEWER(부서보고자): 조정시간/연장시간/내용 수정은 가능하지만, 부서확인·승인/거절은 불가
#   - EMPLOYEE(직원) 및 real_role 조회 실패: 이 관리화면 자체를 쓸 수 없는 것으로 간주
_EDIT_ROLES = {"MANAGER", "DEPT_MANAGER", "DEPT_VIEWER"}
_APPROVE_ROLES = {"MANAGER", "DEPT_MANAGER"}


def can_edit_adjustment(user: dict) -> bool:
    if not user:
        return False
    return user.get("real_role") in _EDIT_ROLES


def can_approve_or_confirm(user: dict) -> bool:
    if not user:
        return False
    return user.get("real_role") in _APPROVE_ROLES


def normalize_hhmm(raw: str):
    s = (raw or "").strip()
    if not s or s == "-":
        return "", None
    m = TIME_HHMM_RE.match(s)
    if m:
        hh, mm = m.group(1), m.group(2)
        return f"{hh}{mm}", f"{hh}:{mm}:00"
    m = TIME_HHMM_COLON_RE.match(s)
    if m:
        hh, mm = m.group(1), m.group(2)
        return f"{hh}{mm}", f"{hh}:{mm}:00"
    raise ValueError(f"시간 형식이 올바르지 않습니다: {raw} (HHMM 예: 0730, 2300)")


def minutes_to_hours_str(minutes) -> str:
    if minutes in (None, ""):
        return "-"
    try:
        m = int(minutes)
    except (TypeError, ValueError):
        return "-"
    hours = m / 60
    s = f"{hours:.2f}".rstrip("0").rstrip(".")
    return s or "0"


def hours_str_to_minutes(val: str):
    s = (val or "").strip()
    if not s:
        return None
    try:
        hours = float(s)
    except ValueError:
        raise ValueError(f"연장(시간)은 숫자로 입력하세요 (예: 1, 1.5): {val}")
    if hours < 0:
        raise ValueError("연장(시간)은 0 이상이어야 합니다.")
    return round(hours * 60)


def hhmm_to_api(hhmm: str):
    s = (hhmm or "").strip()
    if not s or s == "-":
        return None
    if len(s) == 4 and s.isdigit():
        return f"{s[:2]}:{s[2:]}:00"
    return None


_MONTH_MAP = {
    "Jan": 1, "Feb": 2, "Mar": 3, "Apr": 4, "May": 5, "Jun": 6,
    "Jul": 7, "Aug": 8, "Sep": 9, "Oct": 10, "Nov": 11, "Dec": 12,
}
_JS_DATE_RE = re.compile(
    r"^(?:[A-Za-z]{3}\s+)?([A-Za-z]{3})\s+(\d{1,2})\s+(\d{4})(?:\s+(\d{2}):(\d{2})(?::(\d{2}))?)?"
)


def format_timestamp_kst(raw) -> str:
    if not raw:
        return "-"
    s = str(raw).strip()
    try:
        iso_s = s.replace("Z", "+00:00")
        dt = datetime.fromisoformat(iso_s)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt.astimezone(KST).strftime("%Y-%m-%d %H:%M:%S")
    except Exception:
        pass
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M"):
        try:
            return datetime.strptime(s[:19], fmt).strftime("%Y-%m-%d %H:%M:%S")
        except Exception:
            continue
    m = _JS_DATE_RE.match(s)
    if m:
        mon = _MONTH_MAP.get(m.group(1))
        if mon:
            day = int(m.group(2))
            yr = int(m.group(3))
            hh = int(m.group(4) or 0)
            mm = int(m.group(5) or 0)
            ss = int(m.group(6) or 0)
            return f"{yr:04d}-{mon:02d}-{day:02d} {hh:02d}:{mm:02d}:{ss:02d}"
    return s


def format_request_type(row: dict) -> str:
    label = row.get("request_type_label")
    if label:
        return str(label)
    raw = str(row.get("request_type") or row.get("type") or "").strip()
    if not raw:
        return "-"
    upper = raw.upper()
    if upper in REQUEST_TYPE_LABELS:
        return REQUEST_TYPE_LABELS[upper]
    for key, ko in REQUEST_TYPE_LABELS.items():
        if key in upper:
            return ko
    return raw


# ──────────────────────────────────────────────────────────────────────────
# 날짜 선택 위젯 (커스텀 미니 달력 아이콘 적용)
# ──────────────────────────────────────────────────────────────────────────
class CalendarPopup(tk.Toplevel):
    def __init__(self, parent, initial_date: date, on_select):
        super().__init__(parent)
        self.title("날짜 선택")
        self.resizable(False, False)
        self.configure(bg=BG_CARD)
        self.transient(parent.winfo_toplevel())
        self.grab_set()

        self.on_select = on_select
        self.year = initial_date.year
        self.month = initial_date.month
        self.selected = initial_date

        header = tk.Frame(self, bg=BG_CARD, padx=10, pady=8)
        header.pack(fill="x")
        ttk.Button(header, text="‹", width=3, command=self._prev_month).pack(side="left")
        self.month_var = tk.StringVar()
        tk.Label(header, textvariable=self.month_var, font=("맑은 고딕", 11, "bold"),
                 bg=BG_CARD, fg=TEXT_PRIMARY).pack(side="left", expand=True)
        ttk.Button(header, text="›", width=3, command=self._next_month).pack(side="right")

        self.grid_frame = tk.Frame(self, bg=BG_CARD, padx=8, pady=6)
        self.grid_frame.pack()

        self._render()
        self._center_near(parent)

    def _center_near(self, parent):
        self.update_idletasks()
        px = parent.winfo_rootx()
        py = parent.winfo_rooty() + parent.winfo_height() + 4
        self.geometry(f"+{px}+{py}")

    def _prev_month(self):
        if self.month == 1:
            self.year -= 1
            self.month = 12
        else:
            self.month -= 1
        self._render()

    def _next_month(self):
        if self.month == 12:
            self.year += 1
            self.month = 1
        else:
            self.month += 1
        self._render()

    def _render(self):
        for w in self.grid_frame.winfo_children():
            w.destroy()
        self.month_var.set(f"{self.year}년 {self.month:02d}월")

        days = ("월", "화", "수", "목", "금", "토", "일")
        for col, d in enumerate(days):
            fg = "#dc2626" if col == 6 else (ACCENT_BLUE if col == 5 else TEXT_SECONDARY)
            tk.Label(self.grid_frame, text=d, width=4, font=("맑은 고딕", 9, "bold"),
                     bg=BG_CARD, fg=fg).grid(row=0, column=col, pady=(0, 4))

        cal = calendar.Calendar(firstweekday=0)
        for row_idx, week in enumerate(cal.monthdatescalendar(self.year, self.month), start=1):
            for col_idx, d in enumerate(week):
                is_other = d.month != self.month
                is_sel = d == self.selected
                bg = ACCENT_BLUE if is_sel else (BG_SUBTLE if is_other else BG_CARD)
                fg = "#ffffff" if is_sel else ("#94a3b8" if is_other else ("#dc2626" if col_idx == 6 else TEXT_PRIMARY))
                btn = tk.Button(
                    self.grid_frame,
                    text=str(d.day),
                    width=4,
                    relief="flat",
                    bd=0,
                    bg=bg,
                    fg=fg,
                    activebackground=ACCENT_BLUE_BG,
                    font=("맑은 고딕", 9),
                    command=lambda day=d: self._pick(day),
                )
                btn.grid(row=row_idx, column=col_idx, padx=1, pady=1)

    def _pick(self, d: date):
        self.on_select(d.strftime("%Y-%m-%d"))
        self.destroy()


class MiniCalendarButton(tk.Canvas):
    """시스템 기본 이모지 대신 직접 그린 깔끔한 라인형 달력 아이콘 버튼."""
    def __init__(self, parent, command, size=24):
        super().__init__(parent, width=size, height=size, bg=BG_CARD,
                         highlightthickness=1, highlightbackground=BORDER_COLOR, cursor="hand2")
        self.command = command
        self._draw(TEXT_SECONDARY)
        self.bind("<Enter>", lambda e: (self.configure(bg=ACCENT_BLUE_BG, highlightbackground=ACCENT_BLUE), self._draw(ACCENT_BLUE)))
        self.bind("<Leave>", lambda e: (self.configure(bg=BG_CARD, highlightbackground=BORDER_COLOR), self._draw(TEXT_SECONDARY)))
        self.bind("<Button-1>", lambda e: self.command())

    def _draw(self, color):
        self.delete("all")
        # 외곽
        self.create_rectangle(5, 7, 19, 19, outline=color, width=1.4)
        # 상단 바
        self.create_line(5, 11, 19, 11, fill=color, width=1.4)
        # 고리
        self.create_line(9, 4, 9, 8, fill=color, width=1.4)
        self.create_line(15, 4, 15, 8, fill=color, width=1.4)
        # 날짜 점
        for dx in (9, 12, 15):
            self.create_rectangle(dx - 0.8, 14, dx + 0.8, 15.6, fill=color, outline="")


class DatePickerField(tk.Frame):
    def __init__(self, parent, variable: tk.StringVar, width: int = 11, on_change=None):
        super().__init__(parent, bg=BG_CARD)
        self.variable = variable
        self.on_change = on_change

        if HAS_TKCALENDAR:
            try:
                init_dt = datetime.strptime(variable.get(), "%Y-%m-%d").date()
            except ValueError:
                init_dt = date.today()
            self.picker = DateEntry(
                self,
                width=width,
                date_pattern="yyyy-mm-dd",
                textvariable=variable,
                font=("맑은 고딕", 10),
                background=ACCENT_BLUE,
                foreground="#ffffff",
                borderwidth=1,
            )
            self.picker.set_date(init_dt)
            self.picker.pack(side="left")
            if on_change:
                self.picker.bind("<<DateSelected>>", lambda e: on_change())
        else:
            self.entry = ttk.Entry(self, textvariable=variable, width=width, font=("맑은 고딕", 10))
            self.entry.pack(side="left")
            self.icon_btn = MiniCalendarButton(self, command=self._open_popup, size=24)
            self.icon_btn.pack(side="left", padx=(3, 0))
            if on_change:
                self.entry.bind("<Return>", lambda e: on_change())

    def _open_popup(self):
        try:
            current = datetime.strptime(self.variable.get(), "%Y-%m-%d").date()
        except ValueError:
            current = date.today()

        def on_pick(formatted: str):
            self.variable.set(formatted)
            if self.on_change:
                self.on_change()

        CalendarPopup(self, current, on_pick)


# ──────────────────────────────────────────────────────────────────────────
# 조회 범위 헬퍼
# ──────────────────────────────────────────────────────────────────────────
def flatten_department_tree(nodes, depth=0, parent_name="", out=None):
    if out is None:
        out = []
    for n in nodes or []:
        out.append({
            "id": str(n.get("id")),
            "name": n.get("name") or "",
            "parent_name": parent_name,
            "depth": depth,
            "dept_type": n.get("dept_type"),
        })
        flatten_department_tree(n.get("children") or [], depth + 1, n.get("name") or "", out)
    return out


def find_department_node(nodes, target_id):
    for n in nodes or []:
        if str(n.get("id")) == str(target_id):
            return n
        found = find_department_node(n.get("children") or [], target_id)
        if found:
            return found
    return None


def build_scope(user: dict, tree: list) -> dict:
    is_site_admin = bool(user.get("workplace_id"))
    own_dept_id = str(user.get("department_id")) if user.get("department_id") is not None else None

    scope_nodes = tree
    if not is_site_admin and own_dept_id:
        own_node = find_department_node(tree, own_dept_id)
        if own_node:
            scope_nodes = [own_node]

    flat = flatten_department_tree(scope_nodes)
    name_counts = {}
    for item in flat:
        name_counts[item["name"]] = name_counts.get(item["name"], 0) + 1

    options = []
    for item in flat:
        label = item["name"]
        if name_counts.get(item["name"], 0) > 1 and item["parent_name"]:
            label = f"{item['name']} ({item['parent_name']})"
        options.append({
            "label": label,
            "department_id": item["id"],
            "include_descendants": True,
        })

    default_label = None
    for opt in options:
        if opt["department_id"] == own_dept_id:
            default_label = opt["label"]
            break

    return {
        "options": options,
        "default_label": default_label,
        "own_department_id": own_dept_id,
    }


def classify_group_strict(group_label: str):
    """그룹 이름 → "주간"/"A"~"D". 조로 읽히지 않으면(휴가 등) None"""
    s = (group_label or "").strip().upper()
    if "주간" in s or "DAY" in s or "일근" in s:
        return "주간"
    for key in ("A", "B", "C", "D"):
        if s == key or s.startswith(f"{key}조") or s.startswith(f"{key}-") or s.startswith(f"{key}_") or f" {key}" in s:
            return key
        if s.endswith(f" {key}") or s.endswith(f"({key})"):
            return key
    return None


def classify_group_bucket(group_label: str) -> str:
    return classify_group_strict(group_label) or "주간"


# ──────────────────────────────────────────────────────────────────────────
# API 클라이언트
# ──────────────────────────────────────────────────────────────────────────
class ApiError(Exception):
    pass


class WorksAdminClient:
    def __init__(self):
        self.session = requests.Session()
        self.token = None
        self.user = None
        self.scope = None

    def login(self, emp_no: str, password: str):
        resp = self.session.post(
            f"{BASE_URL}/api/auth/login",
            json={"emp_no": emp_no, "password": password},
            timeout=10,
        )
        body = self._parse(resp)
        data = body.get("data") or {}
        token, user = data.get("token"), data.get("user")
        if not token or not user:
            raise ApiError("로그인 응답 형식이 올바르지 않습니다.")
        self.token = token
        self.user = user

        # 실제 세분화된 권한(MANAGER/DEPT_MANAGER/DEPT_VIEWER/EMPLOYEE)은 /api/auth/login 응답에는
        # 항상 "MANAGER"로만 오고, /api/system/users/{id}를 호출해야 진짜 role이 나옴.
        # EMPLOYEE 등급은 이 API 자체가 403을 주므로, 실패하면 수정/승인 권한 없음으로 간주한다.
        try:
            real_role = self.fetch_real_role(user.get("id"))
        except Exception:
            real_role = None
        self.user["real_role"] = real_role

        try:
            tree = self.get_department_tree()
        except ApiError:
            tree = []
        self.scope = build_scope(user, tree)
        return user

    def fetch_real_role(self, user_id):
        if not user_id:
            return None
        try:
            resp = self.session.get(
                f"{BASE_URL}/api/system/users/{user_id}",
                headers=self._auth_headers(), timeout=10,
            )
        except requests.RequestException:
            return None
        if resp.status_code != 200:
            return None
        try:
            data = resp.json().get("data") or {}
        except ValueError:
            return None
        return data.get("role")

    def get_attendances(self, work_date: str, department_id, include_descendants: bool = True) -> list:
        """그 날짜·부서의 출퇴근 기록(비콘) 전체 — 기록마다 updated_at(마지막 변경 시각)이 있다"""
        out, page = [], 1
        while page <= 20:
            resp = self.session.get(
                f"{BASE_URL}/api/attendances", headers=self._auth_headers(), timeout=15,
                params={"start_date": work_date, "end_date": work_date, "page": page, "size": 100,
                        "department_id": department_id,
                        "include_descendants": "true" if include_descendants else "false"})
            body = self._parse(resp)
            rows = body.get("data") or []
            out.extend(rows)
            if not rows or len(out) >= int(body.get("total") or 0):
                break
            page += 1
        return out

    def get_attendance_changes(self, attendance_id) -> list:
        """출퇴근 기록 1건의 변경 이력(전→후 값, 변경자, 사유)"""
        resp = self.session.get(f"{BASE_URL}/api/attendances/{attendance_id}/change-history",
                                headers=self._auth_headers(), timeout=10)
        return self._parse(resp).get("data") or []

    def get_user_position(self, user_id):
        """사용자 1명의 직급(position). 실패하면 None. 성공한 값은 프로그램을 켜 둔 동안 기억."""
        cache = self.__dict__.setdefault("_pos_cache", {})
        key = str(user_id)
        if key in cache:
            return cache[key]
        pos = None
        try:
            resp = self.session.get(f"{BASE_URL}/api/system/users/{user_id}",
                                    headers=self._auth_headers(), timeout=10)
            if resp.status_code == 200:
                pos = (resp.json().get("data") or {}).get("position")
        except (requests.RequestException, ValueError):
            pos = None
        if pos:
            cache[key] = pos
        return pos

    def positions_for(self, ids) -> dict:
        """{id문자열: 직급}. 1명씩 조회해 보고, 못 찾은 사람은 사용자 목록(페이지)에서 찾는다."""
        cache = self.__dict__.setdefault("_pos_cache", {})
        out = {}
        for i in ids:
            p = self.get_user_position(i)
            if p:
                out[str(i)] = p
        missing = {str(i) for i in ids} - set(out)
        page, seen = 1, 0
        while missing and page <= 15:
            try:
                resp = self.session.get(
                    f"{BASE_URL}/api/system/users", headers=self._auth_headers(), timeout=15,
                    params={"page": page, "size": 100, "status": "ACTIVE",
                            "department_id": USERS_ROOT_DEPT_ID, "include_descendants": "true"})
                if resp.status_code != 200:
                    break
                body = resp.json()
            except (requests.RequestException, ValueError):
                break
            users = body.get("data") or []
            if not users:
                break
            for u in users:
                uid = str(u.get("id"))
                if uid in missing and u.get("position"):
                    out[uid] = u["position"]
                    cache[uid] = u["position"]
                    missing.discard(uid)
            seen += len(users)
            if seen >= int(body.get("total") or 0):
                break
            page += 1
        return out

    def get_holidays(self, year: int) -> dict:
        """{날짜문자열(YYYY-MM-DD): 공휴일/기념일 이름} 딕셔너리로 반환. 실패하면 빈 dict."""
        try:
            resp = self.session.get(
                f"{BASE_URL}/api/settings/holidays",
                headers=self._auth_headers(), params={"year": year}, timeout=10,
            )
            body = self._parse(resp)
        except (ApiError, requests.RequestException):
            return {}
        rows = body.get("data")
        if rows is None:
            rows = body if isinstance(body, list) else []
        hol_map = {}
        for h in rows:
            d = h.get("holiday_date") or h.get("date") or h.get("solar_date")
            name = h.get("name") or h.get("holiday_name") or "공휴일"
            if d:
                hol_map[str(d)[:10]] = name
        return hol_map

    def get_department_tree(self):
        resp = self.session.get(
            f"{BASE_URL}/api/departments/tree",
            headers=self._auth_headers(),
            params={"active": "active"},
            timeout=15,
        )
        return self._parse(resp).get("data") or []

    def _auth_headers(self):
        return {"Authorization": f"Bearer {self.token}"}

    @staticmethod
    def _parse(resp: requests.Response):
        try:
            body = resp.json()
        except ValueError:
            raise ApiError(f"서버 응답을 해석할 수 없습니다 (HTTP {resp.status_code}).")
        if resp.status_code == 401:
            raise ApiError("로그인이 만료되었거나 사번/비밀번호가 올바르지 않습니다.")
        if resp.status_code >= 400:
            msg = body.get("message") or f"요청이 실패했습니다 (HTTP {resp.status_code})."
            raise ApiError(msg)
        return body

    def get_daily_report(self, work_date: str, department_id, include_descendants: bool = True):
        params = {
            "work_date": work_date,
            "department_id": department_id,
            "include_descendants": str(include_descendants).lower(),
        }
        resp = self.session.get(
            f"{BASE_URL}/api/work-status/report",
            headers=self._auth_headers(),
            params=params,
            timeout=15,
        )
        return self._parse(resp).get("data") or {}

    def department_confirm(self, work_date: str, department_id, include_descendants: bool = True):
        resp = self.session.post(
            f"{BASE_URL}/api/work-status/department-confirm",
            headers=self._auth_headers(),
            json={
                "work_date": work_date,
                "department_id": department_id,
                "include_descendants": include_descendants,
            },
            timeout=15,
        )
        return self._parse(resp)

    def update_adjustment(self, schedule_id, employee_id, work_date: str, start_time=None, end_time=None,
                          overtime_minutes=None, adjusted_is_next_day=False, note=None):
        payload = {
            "schedule_id": int(schedule_id),
            "employee_id": int(employee_id),
            "work_date": work_date,
            "adjusted_start_time": start_time,
            "adjusted_end_time": end_time,
            "overtime_minutes": overtime_minutes,
            "adjusted_is_next_day": bool(adjusted_is_next_day),
            "note": note,
        }
        resp = self.session.put(
            f"{BASE_URL}/api/work-status/report-adjustments",
            headers=self._auth_headers(),
            json=payload,
            timeout=15,
        )
        return self._parse(resp).get("data") or {}

    # 2026-12-21 F12로 실제 확인됨: GET /api/requests?page=&size=&department_id=&include_descendants=&start_date=&end_date=
    REQUEST_LIST_PATH = "/api/requests"
    REQUEST_LIST_PAGE_SIZE = 100
    REQUEST_LIST_MAX_PAGES = 20  # 안전장치 (최대 2000건)

    def get_requests(self, start_date: str, end_date: str, department_id,
                     include_descendants: bool = True, keyword: str = ""):
        all_rows = []
        page = 1
        while page <= self.REQUEST_LIST_MAX_PAGES:
            params = {
                "page": page,
                "size": self.REQUEST_LIST_PAGE_SIZE,
                "department_id": department_id,
                "include_descendants": str(include_descendants).lower(),
                "start_date": start_date,
                "end_date": end_date,
            }
            resp = self.session.get(
                f"{BASE_URL}{self.REQUEST_LIST_PATH}",
                headers=self._auth_headers(),
                params=params,
                timeout=15,
            )
            body = self._parse(resp)
            data = body.get("data")
            if data is None:
                data = body if isinstance(body, list) else []
            all_rows.extend(data)
            total = body.get("total")
            if not data or (total is not None and len(all_rows) >= total) or len(data) < self.REQUEST_LIST_PAGE_SIZE:
                break
            page += 1

        if keyword:
            kw = keyword.strip()
            all_rows = [
                r for r in all_rows
                if kw in str(r.get("emp_no", "")) or kw in str(r.get("employee_name", r.get("name", "")))
            ]
        return all_rows

    def approve_request(self, request_id, next_day: bool = False, work_date: str = None):
        payload = {"nextDay": next_day, "work_date": work_date} if next_day else {}
        resp = self.session.put(
            f"{BASE_URL}/api/requests/{request_id}/approve",
            headers=self._auth_headers(),
            json=payload,
            timeout=15,
        )
        return self._parse(resp).get("data") or {}

    def reject_request(self, request_id, reason: str = ""):
        # 2026-12-21 F12로 실제 확인됨: 필드명은 "reason"이 아니라 "reject_reason"
        resp = self.session.put(
            f"{BASE_URL}/api/requests/{request_id}/reject",
            headers=self._auth_headers(),
            json={"reject_reason": reason},
            timeout=15,
        )
        return self._parse(resp).get("data") or {}


# ──────────────────────────────────────────────────────────────────────────
# 메인 애플리케이션
# ──────────────────────────────────────────────────────────────────────────
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(f"{APP_TITLE} {APP_VERSION}")
        self.configure(bg=BG_APP)

        try:
            self.iconbitmap(resource_path("icon.ico"))
        except Exception:
            pass

        if HAS_SV_TTK:
            sv_ttk.set_theme("light")

        self._init_styles()

        self.client = WorksAdminClient()
        self.container = tk.Frame(self, bg=BG_APP)
        self.container.pack(fill="both", expand=True)
        self.current_frame = None
        self.show_login()

    def _center_window(self, width: int, height: int):
        self.update_idletasks()
        sw = self.winfo_screenwidth()
        sh = self.winfo_screenheight()
        x = max(0, (sw - width) // 2)
        y = max(0, (sh - height) // 2)
        self.geometry(f"{width}x{height}+{x}+{y}")

    def _init_styles(self):
        style = ttk.Style(self)
        style.configure(".", font=("맑은 고딕", 10), foreground=TEXT_PRIMARY)
        style.configure("TFrame", background=BG_APP)
        style.configure("Card.TFrame", background=BG_CARD)
        style.configure("TButton", font=("맑은 고딕", 10), padding=(8, 4))
        style.configure("TLabel", font=("맑은 고딕", 10), foreground=TEXT_PRIMARY, background=BG_CARD)
        style.configure("TCombobox", font=("맑은 고딕", 10))
        style.configure("Treeview", font=("맑은 고딕", 10), rowheight=29, foreground=TEXT_PRIMARY,
                        background=BG_CARD, fieldbackground=BG_CARD, borderwidth=0)
        style.configure("Treeview.Heading", font=("맑은 고딕", 10, "bold"), foreground=TEXT_SECONDARY,
                        background="#f1f5f9", padding=(4, 6), relief="flat")
        style.map("Treeview", background=[("selected", "#dbeafe")], foreground=[("selected", TEXT_PRIMARY)])

    def show_login(self):
        self.resizable(False, False)
        self.minsize(380, 460)
        self._center_window(440, 520)
        self._switch(LoginFrame(self.container, self))

    def show_main(self):
        self.resizable(True, True)
        self.minsize(1180, 740)
        self._center_window(1440, 880)
        self._switch(MainFrame(self.container, self))

    def _switch(self, frame):
        if self.current_frame is not None:
            self.current_frame.destroy()
        self.current_frame = frame
        frame.pack(fill="both", expand=True)

    def run_async(self, fn, on_done=None, on_error=None):
        def worker():
            try:
                result = fn()
            except Exception as e:
                if on_error:
                    self.after(0, lambda err=e: on_error(err))
                return
            if on_done:
                self.after(0, lambda res=result: on_done(res))
        threading.Thread(target=worker, daemon=True).start()


class LoginFrame(tk.Frame):
    def __init__(self, parent, app: App):
        super().__init__(parent, bg=BG_APP)
        self.app = app

        cfg = load_local_config()
        saved_emp = cfg.get("saved_emp_no", "")
        remember_emp = bool(cfg.get("remember_emp_no", True))

        bg = tk.Frame(self, bg=BG_APP, padx=24, pady=24)
        bg.pack(fill="both", expand=True)

        card = tk.Frame(bg, bg=BG_CARD, highlightbackground=BORDER_COLOR, highlightthickness=1, padx=28, pady=26)
        card.pack(fill="both", expand=True)

        self._logo_img = None
        if HAS_PIL:
            try:
                img = Image.open(resource_path("icon.ico")).resize((44, 44), Image.Resampling.LANCZOS)
                self._logo_img = ImageTk.PhotoImage(img)
                tk.Label(card, image=self._logo_img, bg=BG_CARD).pack(pady=(0, 8))
            except Exception:
                pass

        tk.Label(card, text=APP_TITLE, font=("맑은 고딕", 17, "bold"), bg=BG_CARD, fg=TEXT_PRIMARY).pack()
        tk.Label(card, text=APP_ORG, font=("맑은 고딕", 10), bg=BG_CARD, fg=TEXT_MUTED).pack(pady=(2, 20))

        tk.Label(card, text="사번", font=("맑은 고딕", 10, "bold"), bg=BG_CARD, fg=TEXT_SECONDARY).pack(anchor="w")
        self.emp_no_var = tk.StringVar(value=saved_emp if remember_emp else "")
        emp_entry = ttk.Entry(card, textvariable=self.emp_no_var, font=("맑은 고딕", 10))
        emp_entry.pack(fill="x", pady=(4, 12), ipady=4)

        tk.Label(card, text="비밀번호", font=("맑은 고딕", 10, "bold"), bg=BG_CARD, fg=TEXT_SECONDARY).pack(anchor="w")
        pw_wrap = tk.Frame(card, bg=BG_CARD)
        pw_wrap.pack(fill="x", pady=(4, 8))

        self.password_var = tk.StringVar()
        pw_entry = ttk.Entry(pw_wrap, textvariable=self.password_var, show="●", font=("맑은 고딕", 10))
        pw_entry.pack(side="left", fill="x", expand=True, ipady=4)

        toggle_btn = ttk.Button(pw_wrap, text="보기", width=6, command=lambda: self._toggle_pw(pw_entry, toggle_btn))
        toggle_btn.pack(side="left", padx=(6, 0))

        self.remember_var = tk.BooleanVar(value=remember_emp)
        ttk.Checkbutton(card, text="사번 저장", variable=self.remember_var).pack(anchor="w", pady=(2, 10))

        self.status_var = tk.StringVar(value="")
        tk.Label(card, textvariable=self.status_var, font=("맑은 고딕", 9), bg=BG_CARD, fg="#dc2626",
                 wraplength=320, justify="center").pack(pady=(0, 6))

        self.login_btn = ttk.Button(card, text="로그인", command=self.try_login)
        if HAS_SV_TTK:
            self.login_btn.configure(style="Accent.TButton")
        self.login_btn.pack(fill="x", ipady=5)

        if self.emp_no_var.get():
            pw_entry.focus_set()
        else:
            emp_entry.focus_set()

        emp_entry.bind("<Return>", lambda e: pw_entry.focus_set())
        pw_entry.bind("<Return>", lambda e: self.try_login())

    @staticmethod
    def _toggle_pw(entry: ttk.Entry, btn: ttk.Button):
        if entry.cget("show"):
            entry.configure(show="")
            btn.configure(text="숨김")
        else:
            entry.configure(show="●")
            btn.configure(text="보기")

    def try_login(self):
        emp_no = self.emp_no_var.get().strip()
        password = self.password_var.get()
        if not emp_no or not password:
            self.status_var.set("사번과 비밀번호를 입력하세요.")
            return

        save_local_config({
            "remember_emp_no": self.remember_var.get(),
            "saved_emp_no": emp_no if self.remember_var.get() else "",
        })

        self.status_var.set("로그인 중...")
        self.login_btn.state(["disabled"])

        def do_login():
            return self.app.client.login(emp_no, password)

        def on_done(_user):
            self.app.show_main()

        def on_error(err):
            self.status_var.set(str(err))
            self.login_btn.state(["!disabled"])

        self.app.run_async(do_login, on_done, on_error)


class ShiftCalendarWindow(tk.Toplevel):
    """교대근무 캘린더 (A~D조 20일 주기 + 공휴일/기념일) - Canvas 가상 스크롤 렌더링."""

    COL_WIDTHS = (
        ("날짜", 150),
        ("요일", 56),
        ("A조", 78),
        ("B조", 78),
        ("C조", 78),
        ("D조", 78),
        ("공휴일/기념일", 240),
    )
    SHIFT_COLORS = {
        "조": ("#fef9c3", "#854d0e"),
        "야": ("#e0f2fe", "#0369a1"),
        "석": ("#ffe4e6", "#b91c1c"),
    }
    WEEKDAY_NAMES = ("월", "화", "수", "목", "금", "토", "일")
    ROW_H = 30
    HEADER_H = 32
    PAD_X = 12

    def __init__(self, parent, app: App):
        super().__init__(parent, bg=BG_CARD)
        self.app = app
        self.year = datetime.now().year
        self._holiday_cache = {}
        self._dates = []
        self._today_idx = None

        total_w = sum(w for _, w in self.COL_WIDTHS)
        self.title("교대 캘린더")
        self.geometry(f"{total_w + self.PAD_X * 2 + 22}x660")
        self.minsize(total_w + self.PAD_X * 2 + 22, 420)
        self.transient(parent.winfo_toplevel())

        top = tk.Frame(self, bg=BG_CARD, padx=self.PAD_X, pady=10)
        top.pack(fill="x")

        ttk.Button(top, text="◀", width=3, command=lambda: self._change_year(-1)).pack(side="left")
        self.year_var = tk.StringVar()
        tk.Label(
            top, textvariable=self.year_var, font=("맑은 고딕", 12, "bold"),
            bg=BG_CARD, fg=TEXT_PRIMARY, width=8, anchor="center",
        ).pack(side="left", padx=4)
        ttk.Button(top, text="▶", width=3, command=lambda: self._change_year(1)).pack(side="left")
        ttk.Button(top, text="오늘로 이동", command=self._scroll_to_today).pack(side="left", padx=(14, 0))

        legend = tk.Frame(top, bg=BG_CARD)
        legend.pack(side="right")
        for label in ("조", "야", "석"):
            bg, fg = self.SHIFT_COLORS[label]
            tk.Label(
                legend, text=f" {label} ", bg=bg, fg=fg,
                font=("맑은 고딕", 9, "bold"), padx=4, pady=1,
            ).pack(side="left", padx=2)

        grid_wrap = tk.Frame(
            self, bg=BG_CARD, highlightbackground=BORDER_COLOR, highlightthickness=1,
        )
        grid_wrap.pack(fill="both", expand=True, padx=self.PAD_X, pady=(0, 12))

        self.canvas = tk.Canvas(
            grid_wrap, bg=BG_CARD, highlightthickness=0, bd=0,
        )
        self.vsb = ttk.Scrollbar(grid_wrap, orient="vertical", command=self._on_scrollbar)
        self.canvas.configure(yscrollcommand=self._on_canvas_yscroll)

        self.canvas.pack(side="left", fill="both", expand=True)
        self.vsb.pack(side="right", fill="y")

        self._scroll_offset = 0  # 픽셀 단위 스크롤 위치
        self.canvas.bind("<Configure>", lambda e: self._redraw())
        self.canvas.bind("<MouseWheel>", self._on_mousewheel)

        self._render_year(self.year)

    def _change_year(self, delta: int):
        self.year += delta
        self._render_year(self.year)

    def _get_holidays(self, year: int) -> dict:
        if year not in self._holiday_cache:
            try:
                self._holiday_cache[year] = self.app.client.get_holidays(year)
            except Exception:
                self._holiday_cache[year] = {}
        return self._holiday_cache[year]

    def _render_year(self, year: int):
        self.year_var.set(f"{year}년")
        self._holidays = self._get_holidays(year)
        today_str = datetime.now().strftime("%Y-%m-%d")

        self._dates = []
        self._today_idx = None
        d = date(year, 1, 1)
        end_d = date(year, 12, 31)
        idx = 0
        while d <= end_d:
            ds = d.strftime("%Y-%m-%d")
            if ds == today_str:
                self._today_idx = idx
            self._dates.append((d, ds))
            d += timedelta(days=1)
            idx += 1

        self._scroll_offset = 0
        self._redraw()
        if self._today_idx is not None:
            self._scroll_to_today()

    def _total_body_h(self) -> int:
        return len(self._dates) * self.ROW_H

    def _max_scroll(self) -> int:
        view_h = max(1, self.canvas.winfo_height() - self.HEADER_H)
        return max(0, self._total_body_h() - view_h)

    def _on_scrollbar(self, *args):
        if args[0] == "moveto":
            frac = float(args[1])
            self._scroll_offset = int(frac * self._max_scroll())
        elif args[0] == "scroll":
            amount = int(args[1])
            unit = args[2]
            step = self.ROW_H * 3 if unit == "units" else max(self.ROW_H, self.canvas.winfo_height() - self.HEADER_H)
            self._scroll_offset = max(0, min(self._max_scroll(), self._scroll_offset + amount * step))
        self._redraw()

    def _on_canvas_yscroll(self, first, last):
        self.vsb.set(first, last)

    def _on_mousewheel(self, event):
        if not event.delta:
            return
        steps = int(-1 * (event.delta / 120)) * 3
        self._scroll_offset = max(0, min(self._max_scroll(), self._scroll_offset + steps * self.ROW_H))
        self._redraw()

    def _scroll_to_today(self):
        current_year = datetime.now().year
        if self.year != current_year:
            self.year = current_year
            self._render_year(self.year)
            return
        if self._today_idx is None:
            return
        view_h = max(1, self.canvas.winfo_height() - self.HEADER_H)
        target = max(0, self._today_idx * self.ROW_H - view_h // 3)
        self._scroll_offset = min(self._max_scroll(), target)
        self._redraw()

    def _sync_scrollbar(self):
        total = max(1, self._total_body_h())
        view_h = max(1, self.canvas.winfo_height() - self.HEADER_H)
        if total <= view_h:
            self.vsb.set(0.0, 1.0)
            return
        first = self._scroll_offset / total
        last = min(1.0, (self._scroll_offset + view_h) / total)
        self.vsb.set(first, last)

    def _redraw(self):
        c = self.canvas
        c.delete("all")
        w_total = sum(w for _, w in self.COL_WIDTHS)
        canvas_w = max(c.winfo_width(), w_total)
        canvas_h = max(c.winfo_height(), self.HEADER_H + self.ROW_H)

        self._scroll_offset = max(0, min(self._max_scroll(), self._scroll_offset))
        self._sync_scrollbar()

        body_top = self.HEADER_H
        first_row = self._scroll_offset // self.ROW_H
        y_start = body_top - (self._scroll_offset % self.ROW_H)
        visible_count = (canvas_h - body_top) // self.ROW_H + 3

        today_str = datetime.now().strftime("%Y-%m-%d")

        # 본문 행 그리기
        for i in range(visible_count):
            row_idx = first_row + i
            if row_idx >= len(self._dates):
                break
            d, ds = self._dates[row_idx]
            y0 = y_start + i * self.ROW_H
            y1 = y0 + self.ROW_H
            if y1 < body_top:
                continue

            is_today = ds == today_str
            row_bg = "#eff6ff" if is_today else (BG_SUBTLE if row_idx % 2 == 1 else BG_CARD)
            c.create_rectangle(0, y0, canvas_w, y1, fill=row_bg, outline="")

            x = 0
            wd = d.weekday()
            for col_idx, (col_name, col_w) in enumerate(self.COL_WIDTHS):
                x0, x1 = x, x + col_w
                if col_name == "날짜":
                    txt = f"● {ds}" if is_today else ds
                    fg = ACCENT_BLUE_DARK if is_today else TEXT_PRIMARY
                    font = ("맑은 고딕", 10, "bold") if is_today else ("맑은 고딕", 10)
                    c.create_text((x0 + x1) / 2, (y0 + y1) / 2, text=txt, fill=fg, font=font)
                elif col_name == "요일":
                    fg = "#dc2626" if wd == 6 else (ACCENT_BLUE if wd == 5 else TEXT_PRIMARY)
                    c.create_text((x0 + x1) / 2, (y0 + y1) / 2, text=self.WEEKDAY_NAMES[wd], fill=fg, font=("맑은 고딕", 10))
                elif col_name in ("A조", "B조", "C조", "D조"):
                    team = col_name[0]
                    label = get_shift_label(d, team)
                    if label in self.SHIFT_COLORS:
                        bg, fg = self.SHIFT_COLORS[label]
                        c.create_rectangle(x0 + 6, y0 + 5, x1 - 6, y1 - 5, fill=bg, outline="")
                        c.create_text((x0 + x1) / 2, (y0 + y1) / 2, text=label, fill=fg, font=("맑은 고딕", 9, "bold"))
                    else:
                        c.create_text((x0 + x1) / 2, (y0 + y1) / 2, text=label, fill=TEXT_MUTED, font=("맑은 고딕", 9))
                else:
                    hol = self._holidays.get(ds, "")
                    if hol:
                        c.create_text(x0 + 10, (y0 + y1) / 2, text=hol, fill="#dc2626", font=("맑은 고딕", 10, "bold"), anchor="w")

                # 1px 세로 구분선
                if col_idx > 0:
                    c.create_line(x0, y0, x0, y1, fill=BORDER_COLOR, width=1)
                x = x1

            # 1px 가로 구분선
            c.create_line(0, y1, canvas_w, y1, fill=BORDER_COLOR, width=1)

        # 고정 헤더(스크롤에 안 밀리게 맨 위에 덮어 그리기)
        c.create_rectangle(0, 0, canvas_w, self.HEADER_H, fill="#f1f5f9", outline="")
        c.create_line(0, self.HEADER_H, canvas_w, self.HEADER_H, fill="#cbd5e1", width=1)
        x = 0
        for col_idx, (col_name, col_w) in enumerate(self.COL_WIDTHS):
            if col_idx > 0:
                c.create_line(x, 0, x, self.HEADER_H, fill=BORDER_COLOR, width=1)
            c.create_text(x + col_w / 2, self.HEADER_H / 2, text=col_name, fill=TEXT_SECONDARY, font=("맑은 고딕", 9, "bold"))
            x += col_w


def fmt_clock(raw):
    if not raw:
        return "-"
    try:
        return raw.split(" ")[4][:5]
    except Exception:
        return str(raw)


def report_row_to_dict(r, group_label, bucket):
    adj = r.get("adjustment") or {}
    overtime_raw = adj.get("overtime_minutes")
    overtime = minutes_to_hours_str(overtime_raw)
    check_in = fmt_clock(r.get("check_in_time"))
    check_out = fmt_clock(r.get("check_out_time"))
    worked = f"{check_in}-{check_out}" if (check_in != "-" or check_out != "-") else "-"
    adj_start = (adj.get("adjusted_start_time") or "").replace(":", "")[:4]
    adj_end = (adj.get("adjusted_end_time") or "").replace(":", "")[:4]
    note_raw = adj.get("note") or r.get("note") or ""
    status_raw = (r.get("status") or "").upper()
    status = STATUS_LABELS.get(status_raw, status_raw or "-")
    dept_confirm = "완료" if r.get("employee_confirm") else "미확인"
    return {
        "bucket": bucket,
        "group": group_label,
        "emp_no": r.get("emp_no", ""),
        "employee_id": r.get("employee_id"),
        "schedule_id": r.get("schedule_id"),
        "name": r.get("employee_name", ""),
        "position": r.get("employee_position", ""),
        "worked": worked,
        "check_in": check_in,
        "check_out": check_out,
        "adj_start": adj_start or "-",
        "adj_end": adj_end or "-",
        "overtime": overtime,
        "overtime_minutes_raw": adj.get("overtime_minutes"),
        "adjusted_is_next_day": bool(adj.get("adjusted_is_next_day")),
        "note": note_raw or "-",
        "note_raw": note_raw,
        "status": status,
        "dept_confirm": dept_confirm,
        "attendance_id": r.get("attendance_id"),
        "adjusted_at": adj.get("adjusted_at"),
        "adjusted_by": adj.get("adjusted_by_name") or "",
    }


# ──────────────────────────────────────────────────────────────────────────
# 근태현황표 (v3.9) — 일일 근태보고서 자리에 "○○파트 근태 현황" 출력 양식 그대로 표시, 클릭 수정, 자리 이동, 엑셀 출력
# ──────────────────────────────────────────────────────────────────────────
EDIT_LIMIT_DAYS = None  # 예: 14 → 오늘로부터 14일이 지난 날짜는 화면에서 칸을 잠금 (None이면 서버 판단에 맡김)
LAYOUT_FILE = "banwol_sheet_layout.json"  # 파트별 자리(순서) 저장 — 로그인 정보 파일과 별개
SHEET_NOTES = (
    "* 교대근무자는 휴게시간을 포함하여 상기와 같이 근무했음을 확인합니다.",
    "* 본 근태현황표의 근무시간은 인정(조정)시간 기준이며, 실제 출퇴근 기록보다 우선합니다.",
    "* 위 자료는 WorksAdmin 데이터를 출력한 것이며, 원본은 WorksAdmin에 있습니다.",
)
SHEET_BLOCKS = ("주간", "A", "B", "C", "D")
CONFIRM_TEXT = "✔ 확인"


def _layout_path() -> str:
    return data_file_path(LAYOUT_FILE)


def load_layouts() -> dict:
    """{부서ID: {"name": 파트명, "blocks": {"A": [사번...], ...}}}"""
    try:
        with open(_layout_path(), "r", encoding="utf-8") as f:
            return (json.load(f) or {}).get("parts") or {}
    except Exception:
        return {}


def save_layouts(parts: dict):
    try:
        with open(_layout_path(), "w", encoding="utf-8") as f:
            json.dump({"version": 1, "parts": parts}, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print("자리 저장 실패:", e)


def row_key(row: dict) -> str:
    return str(row.get("emp_no") or f"sid{row.get('schedule_id')}")


def fmt_colon(hhmm: str) -> str:
    s = (hhmm or "").strip()
    if len(s) == 4 and s.isdigit():
        return f"{s[:2]}:{s[2:]}"
    return ""


def fit_note(text: str, width: float, height: float, base: float = 9.0, minimum: float = 5.5,
             step: float = 0.5, line_h: float = 1.28):
    """'내 용' 칸 글씨 자동 축소 (엑셀·PDF용 추정). width/height/글씨크기는 같은 단위(pt 또는 px).
    base부터 minimum까지 줄여가며 칸에 다 들어가는 가장 큰 크기를 고르고, 그래도 넘치면 끝을 '…'로 줄인다.
    반환: (글씨크기, 표시할 글)"""
    text = (text or "").strip()
    if not text:
        return base, ""

    def cw(ch, size):
        if ch == " ":
            return size * 0.3
        return size * (1.0 if ord(ch) >= 0x2E80 else 0.58)

    def n_lines(t, size):
        avail = max(1.0, width) * 0.94
        total = 0
        for para in t.split("\n"):
            cur, lines = 0.0, 1
            for word in para.split(" "):
                w = sum(cw(c, size) for c in word)
                sp = cw(" ", size) if cur else 0
                if cur and cur + sp + w > avail:
                    lines += 1
                    cur = 0.0
                    sp = 0
                if w > avail:  # 한 단어가 한 줄보다 길면 글자 단위로 끊김
                    for c in word:
                        if cur + cw(c, size) > avail:
                            lines += 1
                            cur = 0.0
                        cur += cw(c, size)
                else:
                    cur += sp + w
            total += lines
        return total

    def fits(t, size):
        return n_lines(t, size) * size * line_h <= height

    size = base
    while size >= minimum - 1e-9:
        if fits(text, size):
            return size, text
        size -= step
    size = minimum
    t = text
    while len(t) > 1 and not fits(t + "…", size):
        t = t[:-1].rstrip()
    return size, t + "…"


def sheet_time_lines(row: dict):
    """근무시간 칸 두 줄: (위: 수정출퇴근, 아래: 비콘 출퇴근)"""
    a_s, a_e = row.get("adj_start", "-"), row.get("adj_end", "-")
    top = "" if (a_s == "-" and a_e == "-") else f"{fmt_colon(a_s)}~{fmt_colon(a_e)}"
    ci, co = row.get("check_in", "-"), row.get("check_out", "-")
    bottom = "~" if (ci == "-" and co == "-") else f"{'' if ci == '-' else ci}~{'' if co == '-' else co}"
    return top, bottom


def sheet_bucket_rows(data: dict) -> dict:
    """서버 그룹 → {"주간","A","B","C","D","미분류"}. 휴가 등 조로 읽히지 않는 그룹은 "미분류"."""
    buckets = {b: [] for b in SHEET_BLOCKS}
    buckets["미분류"] = []
    for g in data.get("groups") or []:
        label = g.get("label", "")
        strict = classify_group_strict(label)
        for r in g.get("rows") or []:
            row = report_row_to_dict(r, label, strict or "미분류")
            row["server_block"] = strict
            buckets[strict or "미분류"].append(row)
    return buckets


def _last_n(rows: list) -> int:
    n = 0
    for idx, r in enumerate(rows):
        if r is not None:
            n = idx + 1
    return n


BOSS_RANKS = ["부장", "이사", "상무", "전무", "부사장", "사장", "회장"]  # 부서장 칸에 들어가는 직급(낮음→높음)


def _roster_ids(data: dict) -> set:
    s = set()
    for g in data.get("groups") or []:
        for r in g.get("rows") or []:
            if r.get("employee_id") is not None:
                s.add(str(r["employee_id"]))
    return s


def _confirm_history(data: dict) -> list:
    return (data.get("confirmation") or {}).get("history") or []


def outsider_ids(data: dict) -> list:
    """부서확인을 눌렀지만 근태현황표 명단에 없는 사람의 id (직급을 조회해야 하는 사람)"""
    roster, ids = _roster_ids(data), []
    for h in _confirm_history(data):
        i = h.get("confirmed_by")
        if i is not None and str(i) not in roster and str(i) not in ids:
            ids.append(str(i))
    return ids


def approval_boxes(data: dict, positions: dict = None) -> dict:
    """결재란 내용 {"tam": [담당 이름들], "mid": [중간 칸 이름들], "boss": 부서장 이름 또는 None}
    - 명단 안 사람, 직급에 "(생산)"이 붙은 사람 → 담당 (누른 순서, 여러 줄)
    - 그 외 중 부장급 이상 → 부서장 (직급이 가장 높은 1명, 같으면 마지막에 누른 사람)
    - 그 외(대리·과장·차장·(관리)·직급을 모르는 사람) → 중간 칸"""
    positions = positions or {}
    roster = _roster_ids(data)
    seen, tam, mid, boss, boss_rank = set(), [], [], None, -1
    for h in _confirm_history(data):
        i = h.get("confirmed_by")
        name = h.get("confirmed_by_name") or "-"
        key = str(i) if i is not None else name
        if key in seen:
            continue
        seen.add(key)
        if key in roster:
            tam.append(name)
            continue
        pos = positions.get(key) or ""
        if "(생산)" in pos:
            tam.append(name)
            continue
        core = re.sub(r"\(.*?\)", "", pos).strip()
        if core in BOSS_RANKS:
            rk = BOSS_RANKS.index(core)
            if rk >= boss_rank:
                boss, boss_rank = name, rk
        else:
            mid.append(name)
    return {"tam": tam, "mid": mid, "boss": boss}


def last_confirm_stamp(data: dict) -> str:
    """마지막 부서확인 시각 'YYYY-MM-DD HH:MM:SS' (아무도 안 눌렀으면 "")"""
    stamps = [format_timestamp_kst(h.get("confirmed_at")) for h in _confirm_history(data)]
    stamps = [x for x in stamps if re.match(r"\d{4}-\d\d-\d\d \d\d:\d\d:\d\d$", x)]
    return max(stamps) if stamps else ""


_STAMP_RE = re.compile(r"\d{4}-\d\d-\d\d \d\d:\d\d:\d\d$")


def _ok_stamp(st: str) -> bool:
    return bool(st and _STAMP_RE.match(st))


def _change_line(c: dict) -> str:
    st = format_timestamp_kst(c.get("changed_at"))
    label = {"check_in_time": "출근", "check_out_time": "퇴근"}.get(c.get("field_name"), c.get("field_name") or "기록")

    def tm(v):
        t = format_timestamp_kst(v) if v else ""
        return t[11:19] if _ok_stamp(t) else "미체크"
    typ = {"REQUEST_APPROVED": "요청 승인"}.get(c.get("change_type"), c.get("change_type") or "")
    line = f"{label} {tm(c.get('before_time'))} → {tm(c.get('after_time'))} · {c.get('changed_by_name') or '-'} {st[5:10]} {st[11:16]}"
    if typ:
        line += f" · {typ}"
    if c.get("reason"):
        line += f" · {c['reason']}"
    return line


def boss_confirm_stamp(data: dict, positions: dict = None) -> str:
    """부서장(부장급 이상)이 마지막으로 부서확인을 누른 시각. 명단 안 사람·"(생산)" 직급(담당)은 제외.
    부서장이 아직 안 눌렀거나 직급을 못 불러오면 ""."""
    positions = positions or data.get("_positions") or {}
    roster = _roster_ids(data)
    best = ""
    for h in _confirm_history(data):
        i = h.get("confirmed_by")
        key = str(i) if i is not None else (h.get("confirmed_by_name") or "-")
        if key in roster:
            continue
        pos = positions.get(key) or ""
        if "(생산)" in pos:
            continue
        core = re.sub(r"\(.*?\)", "", pos).strip()
        if core not in BOSS_RANKS:
            continue
        st = format_timestamp_kst(h.get("confirmed_at"))
        if _ok_stamp(st) and st > best:
            best = st
    return best


def mark_late_edits(rows: list, data: dict) -> int:
    """부서장 부서확인 이후에 수정출퇴근/연장/내용이 바뀐 행에 row["late"]=True, row["late_info"]=안내를 붙이고 건수를 반환.
    (adjustment.adjusted_at > 부서장의 마지막 부서확인. 비콘 출퇴근 기록 변경은 보지 않는다)"""
    last = boss_confirm_stamp(data)
    n = 0
    if not last:
        return 0
    for r in rows:
        st = format_timestamp_kst(r.get("adjusted_at")) if r.get("adjusted_at") else ""
        if _ok_stamp(st) and st > last:
            r["late"] = True
            r["late_info"] = (f"수정출퇴근·연장·내용: {r.get('adjusted_by') or '-'} {st[5:10]} {st[11:16]} 수정 "
                              f"(부서장 확인 {last[5:10]} {last[11:16]} 이후)")
            n += 1
    return n


def needs_self_confirm(row: dict) -> bool:
    """근무한 기록(출퇴근 또는 수정시간)이 있는데 본인확인이 없는 사람"""
    worked = any(row.get(k, "-") not in ("-", "", None) for k in ("check_in", "check_out", "adj_start", "adj_end"))
    return worked and row.get("dept_confirm") != "완료"


def mark_missing_self(rows: list, work_date: str) -> int:
    """지난 날짜에 한해 본인확인이 빠진 사람에게 row["need_self"]=True. 건수 반환"""
    if not work_date or work_date >= datetime.now().strftime("%Y-%m-%d"):
        return 0
    n = 0
    for r in rows:
        if needs_self_confirm(r):
            r["need_self"] = True
            n += 1
    return n


BEACON_TOL_MIN = 20  # 수정시각 앞뒤로 봐주는 분


def _hhmm_to_min(v):
    s = str(v or "").replace(":", "").strip()
    if len(s) >= 4 and s[:4].isdigit():
        return int(s[:2]) * 60 + int(s[2:4])
    return None


def _circ_diff(a: int, b: int) -> int:
    d = abs(a - b) % 1440
    return min(d, 1440 - d)


def _signed_diff(a: int, b: int) -> int:
    """a - b 를 하루(1440분) 기준 -720~719 로 접은 값 (자정 넘어가는 야간 근무 대비)"""
    return ((a - b + 720) % 1440) - 720


def mark_beacon_gaps(rows: list, work_date: str, now=None) -> int:
    """비콘은 참고, 수정출퇴근이 기준. 문제인 쪽을 표시: row["bc_in_bad"], row["bc_out_bad"], row["bc_info"].
    - 출근: 비콘이 수정출근보다 20분 넘게 늦거나, 수정출근+20분이 지났는데 비콘이 없음 (일찍 찍은 건 정상)
    - 퇴근: 비콘이 수정퇴근보다 20분 넘게 이르거나(조퇴), 수정퇴근 정각이 지났는데 비콘이 없음 (늦게 찍은 건 정상)
    - 수정시간이 없는 쪽: 지난 날짜에 반대쪽 비콘만 있고 이쪽 비콘이 없으면 표시
    건수(표시된 행 수)를 반환"""
    now = now or datetime.now()
    try:
        base = datetime.strptime(work_date, "%Y-%m-%d")
    except Exception:
        return 0
    past_day = base.date() < now.date()
    tol = timedelta(minutes=BEACON_TOL_MIN)
    n = 0
    for r in rows:
        r.pop("bc_in_bad", None); r.pop("bc_out_bad", None); r.pop("bc_info", None)
        ci, co = r.get("check_in", "-"), r.get("check_out", "-")
        has_ci, has_co = ci not in ("-", "", None), co not in ("-", "", None)
        a_s, a_e = _hhmm_to_min(r.get("adj_start")), _hhmm_to_min(r.get("adj_end"))
        info = []
        bad_in = bad_out = False
        start_dt = end_dt = None
        if a_s is not None:
            start_dt = base + timedelta(minutes=a_s)
        if a_e is not None:
            end_dt = base + timedelta(minutes=a_e)
            if r.get("adjusted_is_next_day") or (a_s is not None and a_e <= a_s):
                end_dt += timedelta(days=1)
        # 출근
        if a_s is not None:
            if has_ci:
                late_by = _signed_diff(_hhmm_to_min(ci), a_s)
                if late_by > BEACON_TOL_MIN:
                    bad_in = True
                    info.append(f"출근 비콘 {ci} — 수정출근 {fmt_colon(r.get('adj_start'))}보다 {late_by}분 늦음")
            elif now > start_dt + tol:
                bad_in = True
                info.append(f"출근 비콘 없음 — 수정출근 {fmt_colon(r.get('adj_start'))} +{BEACON_TOL_MIN}분 경과")
        elif past_day and has_co and not has_ci:
            bad_in = True
            info.append("출근 비콘 없음 (퇴근 비콘만 있음)")
        # 퇴근
        if a_e is not None:
            if has_co:
                early_by = -_signed_diff(_hhmm_to_min(co), a_e)
                if early_by > BEACON_TOL_MIN:
                    bad_out = True
                    info.append(f"퇴근 비콘 {co} — 수정퇴근 {fmt_colon(r.get('adj_end'))}보다 {early_by}분 이름")
            elif now >= end_dt:
                bad_out = True
                info.append(f"퇴근 비콘 없음 — 수정퇴근 {fmt_colon(r.get('adj_end'))} 경과")
        elif past_day and has_ci and not has_co:
            bad_out = True
            info.append("퇴근 비콘 없음 (출근 비콘만 있음)")
        if bad_in or bad_out:
            r["bc_in_bad"], r["bc_out_bad"] = bad_in, bad_out
            r["bc_info"] = "\n".join(info)
            n += 1
    return n


def fetch_beacon_changes(client, data: dict, work_date: str, department_id, include_descendants=True):
    """부서확인이 있는 날만: 그 날 출퇴근 기록을 한 번에 가져오고, 확인 이후 바뀐 기록만 변경 이력을 가져온다.
    권한이 없거나 실패하면 조용히 건너뛴다(비콘 변경 표시만 빠짐)."""
    last = last_confirm_stamp(data)
    if not last:
        return
    try:
        recs = client.get_attendances(work_date, department_id, include_descendants)
    except Exception:
        return
    data["_attendances"] = {str(r.get("id")): r for r in recs}
    flagged = [aid for aid, r in data["_attendances"].items()
               if _ok_stamp(format_timestamp_kst(r.get("updated_at"))) and format_timestamp_kst(r.get("updated_at")) > last]
    changes = {}
    for aid in flagged[:30]:
        try:
            changes[aid] = client.get_attendance_changes(aid)
        except Exception:
            pass
    data["_changes"] = changes


def sheet_entry(data: dict, work_date: str, dept_id) -> dict:
    """현황표 한 장 분량의 데이터.
    - 자리 확정된 파트: 서버 그룹과 상관없이 사번 기준으로 확정한 자리에 배치 (휴가 그룹이어도 제자리)
    - 미확정 파트: 서버 그룹대로 배치, 조로 읽히지 않는 사람(휴가 등)은 "미배치"
    확정 후 새로 들어온 인원도 "미배치"에 표시되어 표에서 빠지지 않는다."""
    buckets = sheet_bucket_rows(data)
    part = load_layouts().get(str(dept_id)) or {}
    confirmed = bool(part.get("confirmed"))
    all_rows = [r for lst in buckets.values() for r in lst]
    late_count = mark_late_edits(all_rows, data)
    missing_self = mark_missing_self(all_rows, work_date)
    mark_beacon_gaps(all_rows, work_date)
    by_key = {row_key(r): r for r in all_rows}
    blocks = {}
    if confirmed:
        saved = part.get("blocks") or {}
        placed = set()
        for b in SHEET_BLOCKS:
            ids = [str(i) if i else "" for i in saved.get(b, [])]
            rows = [by_key.get(i) if i else None for i in ids]
            placed.update(i for i in ids if i)
            for r in rows:
                if r is not None and r.get("server_block") and r["server_block"] != b:
                    r["warn"] = True  # 서버의 조와 확정한 자리의 조가 다름
            blocks[b] = {"ids": ids, "rows": rows, "n": _last_n(rows)}
        un = [row_key(r) for r in all_rows if row_key(r) not in placed]
    else:
        for b in SHEET_BLOCKS:
            rows = list(buckets[b])
            blocks[b] = {"ids": [row_key(r) for r in rows], "rows": rows, "n": len(rows)}
        un = [row_key(r) for r in buckets["미분류"]]
    blocks["미배치"] = {"ids": un, "rows": [by_key[k] for k in un], "n": len(un)}
    return {"title": data.get("department_name", "") or "", "date": work_date,
            "dept_id": str(dept_id), "confirmed": confirmed, "blocks": blocks,
            "approvals": approval_boxes(data, data.get("_positions")), "late_count": late_count,
            "missing_self": missing_self}


def sheet_tiers(blocks: dict, edit_mode: bool = False):
    """[(왼쪽 제목, 왼쪽 블록, 오른쪽 제목, 오른쪽 블록 또는 None)] — 주간은 맨 위, 인원은 전부 왼쪽, 미배치는 맨 아래"""
    tiers = []
    if edit_mode or blocks["주간"]["n"] > 0:
        tiers.append(("주간", "주간", "주간", None))
    tiers.append(("A조", "A", "B조", "B"))
    tiers.append(("C조", "C", "D조", "D"))
    if edit_mode or blocks["미배치"]["n"] > 0:
        tiers.append(("미배치", "미배치", "", None))
    return tiers


def sheet_tier_rows(blocks: dict, lb, rb) -> int:
    nl = blocks[lb]["n"] if lb else 0
    nr = blocks[rb]["n"] if rb else 0
    return max(nl, nr) + 1  # 손으로 추가할 빈 줄 1칸


def date_title(work_date: str) -> str:
    try:
        d = datetime.strptime(work_date, "%Y-%m-%d")
        return f"{d.year} 년 {d.month} 월 {d.day} 일"
    except ValueError:
        return work_date


def _safe_sheet_name(name: str, used: set) -> str:
    base = re.sub(r"[\[\]:*?/\\]", " ", name or "근태현황").strip()[:28] or "근태현황"
    cand, n = base, 2
    while cand in used:
        cand = f"{base[:26]}_{n}"
        n += 1
    used.add(cand)
    return cand


def build_status_workbook(sheets: list, path: str):
    """sheets: sheet_entry() 결과 목록 → 인쇄용 엑셀(A4 세로, 파트당 1시트) 저장"""
    from openpyxl import Workbook
    from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
    from openpyxl.worksheet.properties import PageSetupProperties
    from openpyxl.cell.rich_text import CellRichText, TextBlock
    from openpyxl.cell.text import InlineFont

    FONT = "맑은 고딕"
    hair = Side(style="hair", color="808080")
    thick = Side(style="medium", color="000000")
    gray = PatternFill("solid", fgColor="D9D9D9")
    light = PatternFill("solid", fgColor="EDEDED")
    center = Alignment(horizontal="center", vertical="center", wrap_text=True)

    def outline(ws, r1, c1, r2, c2, side):
        for r in range(r1, r2 + 1):
            for c in range(c1, c2 + 1):
                cell = ws.cell(r, c)
                b = cell.border
                cell.border = Border(
                    left=side if c == c1 else b.left, right=side if c == c2 else b.right,
                    top=side if r == r1 else b.top, bottom=side if r == r2 else b.bottom)

    def inner(ws, r1, c1, r2, c2):
        for r in range(r1, r2 + 1):
            for c in range(c1, c2 + 1):
                ws.cell(r, c).border = Border(left=hair, right=hair, top=hair, bottom=hair)

    wb = Workbook()
    wb.remove(wb.active)
    used = set()
    for sh in sheets:
        blocks = sh["blocks"]
        ws = wb.create_sheet(_safe_sheet_name(sh.get("title"), used))
        for i, w in enumerate([11, 15, 6.5, 14, 11] * 2, start=1):
            ws.column_dimensions[chr(64 + i)].width = w

        ws.merge_cells("A1:E3")
        ws["A1"] = f"{sh.get('title', '')} 근태 현황"
        ws["A1"].font = Font(name=FONT, size=20, bold=True)
        ws["A1"].alignment = center
        ws.merge_cells("A4:E4")
        ws["A4"] = date_title(sh.get("date", ""))
        ws["A4"].font = Font(name=FONT, size=11, bold=True)
        ws["A4"].alignment = Alignment(horizontal="left", vertical="center")

        ap = sh.get("approvals") or {"tam": [], "mid": [], "boss": None}
        ws.merge_cells("F1:F4")
        ws["F1"] = "결\n재"
        ws["F1"].alignment = center
        ws["F1"].font = Font(name=FONT, size=10, bold=True)
        boxes = [("담당", "G", "H", ap["tam"])]
        if ap["mid"]:
            boxes += [("", "I", "I", ap["mid"]), ("부서장", "J", "J", [ap["boss"]] if ap["boss"] else [])]
        else:
            boxes += [("부서장", "I", "J", [ap["boss"]] if ap["boss"] else [])]
        for ttl, c1, c2, names in boxes:
            if c1 != c2:
                ws.merge_cells(f"{c1}1:{c2}1")
                ws.merge_cells(f"{c1}2:{c2}4")
            else:
                ws.merge_cells(f"{c1}2:{c1}4")
            ws[f"{c1}1"] = ttl
            ws[f"{c1}1"].alignment = center
            ws[f"{c1}1"].font = Font(name=FONT, size=9, bold=True)
            names = [n for n in names if n]
            if names:
                ws[f"{c1}2"] = "\n".join(f"{n} ✔" for n in names)
                ws[f"{c1}2"].font = Font(name=FONT, size=11 if len(names) <= 2 else (9 if len(names) == 3 else 8),
                                         bold=True, color="166534")
            ws[f"{c1}2"].alignment = center
        inner(ws, 1, 6, 4, 10)
        outline(ws, 1, 6, 4, 10, thick)
        for rr in range(1, 5):
            ws.row_dimensions[rr].height = 18
        ws.row_dimensions[5].height = 8

        r = 6
        for ltitle, lb, rtitle, rb in sheet_tiers(blocks):
            n = sheet_tier_rows(blocks, lb, rb)
            ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=5)
            ws.merge_cells(start_row=r, start_column=6, end_row=r, end_column=10)
            ws.cell(r, 1, ltitle)
            ws.cell(r, 6, rtitle)
            inner(ws, r, 1, r + 1 + n, 10)
            for c in (1, 6):
                ws.cell(r, c).font = Font(name=FONT, size=11, bold=True)
                ws.cell(r, c).alignment = center
            for c in range(1, 11):
                ws.cell(r, c).fill = gray
            ws.row_dimensions[r].height = 20
            for off in (0, 5):
                for i, h in enumerate(("성 명", "근무시간", "연장", "내 용", "서 명")):
                    cell = ws.cell(r + 1, 1 + off + i, h)
                    cell.font = Font(name=FONT, size=10, bold=True)
                    cell.alignment = center
                    cell.fill = light
            ws.row_dimensions[r + 1].height = 20
            for k in range(n):
                rr = r + 2 + k
                ws.row_dimensions[rr].height = 36
                for off, blk in ((0, lb), (5, rb)):
                    for i in range(5):
                        ws.cell(rr, 1 + off + i).alignment = center
                    row = blocks[blk]["rows"][k] if (blk and k < len(blocks[blk]["rows"]) and k < blocks[blk]["n"]) else None
                    if row is None:
                        continue
                    top, bottom = sheet_time_lines(row)
                    ws.cell(rr, 1 + off, row.get("name", "")).font = Font(name=FONT, size=11, bold=True)
                    ws.cell(rr, 2 + off).value = CellRichText(
                        TextBlock(InlineFont(rFont=FONT, sz=11, b=True, color="1F3A8A"), top + "\n"),
                        TextBlock(InlineFont(rFont=FONT, sz=8, color="666666"), bottom))
                    ot = row.get("overtime", "-")
                    ws.cell(rr, 3 + off, "" if ot == "-" else ot).font = Font(name=FONT, size=10)
                    nsz, ntxt = fit_note(row.get("note_raw", ""), 14 * 5.4, 34, base=9, minimum=5.5)
                    ws.cell(rr, 4 + off, ntxt).font = Font(name=FONT, size=nsz)
                    if row.get("dept_confirm") == "완료":
                        ws.cell(rr, 5 + off, CONFIRM_TEXT).font = Font(name=FONT, size=9, bold=True, color="15803D")
            outline(ws, r, 1, r + 1 + n, 5, thick)
            outline(ws, r, 6, r + 1 + n, 10, thick)
            r += 2 + n

        r += 1
        for t in SHEET_NOTES:
            ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=7)
            ws.cell(r, 1, t).font = Font(name=FONT, size=9)
            r += 1
        ws.merge_cells(start_row=r - 3, start_column=8, end_row=r - 1, end_column=10)
        ws.cell(r - 3, 8, "신대양제지반월(주)").font = Font(name=FONT, size=13, bold=True, color="1F4E9E")
        ws.cell(r - 3, 8).alignment = Alignment(horizontal="right", vertical="center")

        ws.page_setup.paperSize = ws.PAPERSIZE_A4
        ws.page_setup.orientation = "portrait"
        ws.page_setup.fitToWidth = 1
        ws.page_setup.fitToHeight = 1
        ws.sheet_properties.pageSetUpPr = PageSetupProperties(fitToPage=True)
        ws.print_options.horizontalCentered = True
        ws.page_margins.left = ws.page_margins.right = 0.4
        ws.page_margins.top = ws.page_margins.bottom = 0.5
        ws.print_area = f"A1:J{r}"
    wb.save(path)


def find_pdf_browser():
    """PDF 변환에 쓸 엣지/크롬 실행 파일 경로 (없으면 None)"""
    import shutil
    cands = []
    for env in ("PROGRAMFILES(X86)", "PROGRAMFILES", "LOCALAPPDATA"):
        base = os.environ.get(env)
        if not base:
            continue
        cands += [
            os.path.join(base, "Microsoft", "Edge", "Application", "msedge.exe"),
            os.path.join(base, "Google", "Chrome", "Application", "chrome.exe"),
        ]
    cands += ["/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser"]
    for c in cands:
        if os.path.isfile(c):
            return c
    for name in ("msedge", "chrome", "google-chrome", "chromium"):
        p = shutil.which(name)
        if p:
            return p
    return None


def html_to_pdf(html_path: str, pdf_path: str, timeout: int = 60) -> bool:
    """엣지/크롬을 화면 없이 실행해 HTML을 PDF로 저장. 성공하면 True"""
    import subprocess
    import tempfile
    exe = find_pdf_browser()
    if not exe:
        return False
    try:
        if os.path.exists(pdf_path):
            os.remove(pdf_path)
    except OSError:
        return False
    with tempfile.TemporaryDirectory(prefix="banwol_pdf_") as prof:
        cmd = [exe, "--headless=new", "--disable-gpu", "--no-first-run", "--no-sandbox",
               "--no-pdf-header-footer", "--print-to-pdf-no-header",
               "--virtual-time-budget=4000", f"--user-data-dir={prof}",
               f"--print-to-pdf={pdf_path}", Path(html_path).as_uri()]
        kw = {}
        if sys.platform.startswith("win"):
            kw["creationflags"] = 0x08000000  # CREATE_NO_WINDOW
        try:
            subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=timeout, **kw)
        except Exception:
            return False
    return os.path.isfile(pdf_path) and os.path.getsize(pdf_path) > 1000


def build_status_html(sheets: list, path: str, stamp: str = "", auto_print: bool = True):
    """sheets: sheet_entry() 목록 → 인쇄용 HTML(파트당 A4 세로 1장). 브라우저에서 열면 인쇄 창이 뜬다."""
    from html import escape as E

    def names_html(names):
        names = [n for n in names if n]
        if not names:
            return ""
        fs = 13 if len(names) <= 2 else (11 if len(names) == 3 else 9)
        return "".join(f'<div style="font-size:{fs}px">{E(n)} ✔</div>' for n in names)

    pages = []
    for sh in sheets:
        blocks = sh["blocks"]
        ap = sh.get("approvals") or {"tam": [], "mid": [], "boss": None}
        boxes = [("담당", ap["tam"])]
        if ap["mid"]:
            boxes.append(("", ap["mid"]))
        boxes.append(("부서장", [ap["boss"]] if ap["boss"] else []))
        appr = '<table class="appr"><tr><td class="al" rowspan="2">결<br>재</td>' + \
               "".join(f"<th>{E(t)}</th>" for t, _ in boxes) + "</tr><tr>" + \
               "".join(f'<td class="ab">{names_html(n)}</td>' for _, n in boxes) + "</tr></table>"
        out = [f'<section class="page"><div class="top"><div class="ttl"><h1>{E(sh.get("title", ""))} 근태 현황</h1>'
               f'<div class="date">{E(date_title(sh.get("date", "")))}</div></div>{appr}</div>']
        for ltitle, lb, rtitle, rb in sheet_tiers(blocks):
            n = sheet_tier_rows(blocks, lb, rb)
            t = ['<table class="tier"><colgroup>' + "".join(
                f'<col style="width:{w}%">' for w in (6.5, 10.5, 4, 8.5, 6.5) * 2) + "</colgroup>"]
            t.append(f'<tr><th class="bar" colspan="5">{E(ltitle)}</th><th class="bar" colspan="5">{E(rtitle)}</th></tr>')
            t.append("<tr>" + "".join(f'<th class="hd">{h}</th>' for h in ("성 명", "근무시간", "연장", "내 용", "서 명") * 2) + "</tr>")
            for k in range(n):
                cells = []
                for blk in (lb, rb):
                    row = blocks[blk]["rows"][k] if (blk and k < len(blocks[blk]["rows"]) and k < blocks[blk]["n"]) else None
                    if row is None:
                        cells.append("<td></td>" * 5)
                        continue
                    top, bottom = sheet_time_lines(row)
                    ot = row.get("overtime", "-")
                    _nz, _nt = fit_note(row.get("note_raw", ""), 8.5 / 100 * 194 / 25.4 * 96 - 6, 42, base=10, minimum=7)
                    cells.append(
                        f'<td class="nm">{E(row.get("name", ""))}</td>'
                        f'<td class="tm">{f"<b>{E(top)}</b><br>" if top else ""}<small>{E(bottom)}</small></td>'
                        f'<td>{"" if ot == "-" else E(ot)}</td>'
                        f'<td class="nt" style="font-size:{_nz}px">{E(_nt)}</td>'
                        f'<td class="sg">{CONFIRM_TEXT if row.get("dept_confirm") == "완료" else ""}</td>')
                t.append("<tr>" + "".join(cells) + "</tr>")
            t.append("</table>")
            out.append("".join(t))
        out.append('<div class="foot"><div class="notes">' + "".join(f"<div>{E(x)}</div>" for x in (SHEET_NOTES[:-1] + (SHEET_NOTES[-1] + (f" ({stamp})" if stamp else ""),))) +
                   '</div><div class="logo">신대양제지반월(주)</div></div></section>')
        pages.append("".join(out))
    css = """
@page { size: A4 portrait; margin: 8mm; }
* { box-sizing: border-box; }
body { margin: 0; background: #e5e7eb; font-family: 'Malgun Gothic','맑은 고딕',sans-serif; color: #111; }
.bar-tools { position: sticky; top: 0; background: #1f2937; color: #fff; padding: 8px 14px; font-size: 13px; z-index: 5; }
.bar-tools button { margin-left: 10px; padding: 4px 14px; font-size: 13px; cursor: pointer; }
.page { width: 194mm; margin: 12px auto; padding: 0; background: #fff; box-shadow: 0 1px 6px rgba(0,0,0,.3); page-break-after: always; transform-origin: top left; }
.page:last-child { page-break-after: auto; }
.top { display: flex; justify-content: space-between; align-items: flex-start; padding-bottom: 6px; }
.ttl h1 { font-size: 26px; margin: 10px 0 14px 28px; }
.date { font-size: 13px; font-weight: bold; margin-left: 4px; }
.appr { border-collapse: collapse; border: 2px solid #111; }
.appr th, .appr td { border: 1px solid #111; text-align: center; font-size: 11px; }
.appr th { width: 80px; height: 20px; }
.appr .al { width: 24px; font-weight: bold; }
.appr .ab { height: 62px; vertical-align: middle; font-weight: bold; color: #166534; }
.tier { width: 100%; border-collapse: collapse; margin-bottom: 8px; border: 2px solid #111; table-layout: fixed; }
.tier th, .tier td { border: 1px solid #888; text-align: center; font-size: 12px; padding: 2px 3px; overflow: hidden; }
.tier .bar { background: #d9d9d9; font-size: 13px; height: 22px; }
.tier .hd { background: #ececec; font-size: 11px; height: 18px; }
.tier tr:not(:first-child):not(:nth-child(2)) td { height: 36px; }
.tier td:nth-child(5n+1), .tier th:nth-child(5n+1) { border-left: 2px solid #111; }
.tier .bar + .bar { border-left: 2px solid #111; }
.nm { font-weight: bold; font-size: 13px; }
.tm b { color: #1d4ed8; font-size: 13px; }
.tm small { color: #6b7280; font-size: 10px; }
.nt { font-size: 10px; }
.sg { color: #15803d; font-weight: bold; font-size: 11px; }
.foot { display: flex; justify-content: space-between; align-items: flex-end; margin-top: 6px; font-size: 11px; }
.logo { font-size: 17px; font-weight: bold; color: #1f4e9e; }
@media print { body { background: #fff; } .bar-tools { display: none; } .page { margin: 0; box-shadow: none; width: 194mm; } }
"""
    js = """
function fit() {
  var H = 281 / 25.4 * 96;  // A4 높이 - 여백(mm) → px
  document.querySelectorAll('.page').forEach(function (p) {
    p.style.zoom = 1;
    var h = p.scrollHeight;
    if (h > H) { p.style.zoom = (H / h).toFixed(3); }
  });
}
window.addEventListener('load', function () { fit(); if (AUTO_PRINT) { setTimeout(function () { window.print(); }, 400); } });
window.addEventListener('beforeprint', fit);
"""
    js = f"var AUTO_PRINT = {'true' if auto_print else 'false'};\n" + js
    html_doc = ('<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>근태현황 인쇄</title>'
                f"<style>{css}</style></head><body>"
                '<div class="bar-tools">인쇄 창이 자동으로 열립니다. 닫혔으면 <button onclick="window.print()">인쇄</button></div>'
                + "".join(pages) + f"<script>{js}</script></body></html>")
    with open(path, "w", encoding="utf-8") as f:
        f.write(html_doc)


class StatusSheetPanel(tk.Frame):
    """근태현황표 — 출력 양식 모양 그대로 화면에 그리고, 칸 클릭으로 수정, 이름 끌어서 같은 조 안에서 자리 이동"""

    BASE = (96, 136, 56, 118, 92)  # 성명, 근무시간, 연장, 내용, 서명 (기준 폭)
    KEYS = ("name", "time", "ot", "note", "sign")
    LABELS = ("성 명", "근무시간", "연장", "내 용", "서 명")
    F = "맑은 고딕"

    def __init__(self, parent, on_edit=None, can_edit_fn=None, on_confirm=None, info_var=None):
        super().__init__(parent, bg=BG_APP)
        self.on_edit = on_edit
        self.can_edit_fn = can_edit_fn
        self.entry = None
        self.edit_mode = False
        self.work = None
        self.pool = {}
        self.loaded_date = ""
        self.highlight_emp_no = None
        self.k = 1.0
        self._cells, self._slots = [], []
        self._editor = None
        self._editor_commit = None
        self._drag = None
        self._resize_job = None

        # 표 위 한 줄: [대상 n명] [이상 있을 때만 경고 글자] ........ [부서 확인]
        self.banner_var = tk.StringVar(value="")
        self.top_bar = tk.Frame(self, bg=BG_APP)
        self.top_bar.pack(side="top", fill="x", pady=(0, 6))
        self.confirm_btn = ttk.Button(self.top_bar, text="부서 확인", width=14,
                                      command=on_confirm or (lambda: None))
        if HAS_SV_TTK:
            self.confirm_btn.configure(style="Accent.TButton")
        self.confirm_btn.pack(side="right", padx=(0, 18))
        self.info_lbl = tk.Label(self.top_bar, textvariable=info_var or tk.StringVar(), font=("맑은 고딕", 10, "bold"),
                                 bg=BG_APP, fg=ACCENT_BLUE)
        self.info_lbl.pack(side="left")
        self.banner = tk.Label(self.top_bar, textvariable=self.banner_var, font=("맑은 고딕", 9, "bold"), anchor="w",
                               padx=8, pady=2, bg=BG_APP, fg=TEXT_SECONDARY)
        self.canvas = tk.Canvas(self, bg="white", highlightthickness=1, highlightbackground=BORDER_COLOR)
        vsb = ttk.Scrollbar(self, orient="vertical", command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=vsb.set)
        self.canvas.pack(side="left", fill="both", expand=True)
        vsb.pack(side="right", fill="y")
        self.canvas.bind("<ButtonPress-1>", self._on_press)
        self.canvas.bind("<B1-Motion>", self._on_drag)
        self.canvas.bind("<ButtonRelease-1>", self._on_release)
        self.canvas.bind("<Motion>", self._on_motion)
        self.canvas.bind("<Leave>", lambda e: self._show_tip("", e))
        self.canvas.bind("<MouseWheel>", lambda e: self.canvas.yview_scroll(int(-1 * (e.delta / 120)), "units"))
        self.canvas.bind("<Configure>", self._on_resize)
        self._draw()

    # ── 데이터 ────────────────────────────────────────────
    def set_report(self, entry: dict, highlight_emp_no=None):
        self._close_editor()
        self.entry = entry
        self.loaded_date = entry.get("date", "") if entry else ""
        self.highlight_emp_no = highlight_emp_no
        self._update_banner()
        self._draw()
        if highlight_emp_no and entry:
            self._scroll_to_emp(highlight_emp_no)

    def _scroll_to_emp(self, emp_no):
        for s in self._slots:
            if s["row"] is not None and str(s["row"].get("emp_no", "")).strip() == str(emp_no):
                total = float(self.canvas.cget("scrollregion").split()[3]) or 1
                self.canvas.yview_moveto(max(0.0, (s["rect"][1] - 80) / total))
                return

    def reset_layout(self):
        """저장된 자리(확정 포함)를 지운다 → 미확정(서버 그룹대로) 상태로 복귀"""
        if not self.entry:
            return
        parts = load_layouts()
        if parts.pop(self.entry["dept_id"], None) is not None:
            save_layouts(parts)

    # ── 자리 편집 ─────────────────────────────────────────
    ALL_BLOCKS = SHEET_BLOCKS + ("미배치",)

    def begin_edit(self) -> bool:
        if not self.entry:
            return False
        self._close_editor()
        self.edit_mode = True
        self.work = {b: list(self.entry["blocks"][b]["ids"]) for b in self.ALL_BLOCKS}
        self.pool = {row_key(r): r for b in self.ALL_BLOCKS for r in self.entry["blocks"][b]["rows"] if r is not None}
        self._update_banner()
        self._draw()
        return True

    def cancel_edit(self):
        self.edit_mode = False
        self.work = None
        self.pool = {}
        self._update_banner()

    def unplaced_count(self) -> int:
        return sum(1 for i in (self.work or {}).get("미배치", []) if i and i in self.pool)

    def commit_edit(self):
        """작업 중인 자리를 파트별로 json에 저장(확정)하고 편집 모드를 끝낸다"""
        saved = {}
        for b in SHEET_BLOCKS:
            ids = [i for i in self.work[b]]
            while ids and not ids[-1]:
                ids.pop()
            saved[b] = ids
        parts = load_layouts()
        parts[self.entry["dept_id"]] = {"name": self.entry.get("title", ""), "confirmed": True, "blocks": saved}
        save_layouts(parts)
        self.cancel_edit()

    def _rebuild_blocks(self):
        for b in self.ALL_BLOCKS:
            ids = self.work[b]
            rows = [self.pool.get(i) if i else None for i in ids]
            self.entry["blocks"][b].update(ids=ids, rows=rows, n=_last_n(rows))

    def _perm_note(self) -> str:
        if self.can_edit_fn and not self.can_edit_fn():
            return "수정 권한이 없어 조회만 가능합니다."
        if self._locked():
            return f"{EDIT_LIMIT_DAYS}일이 지난 날짜라 수정할 수 없습니다."
        return ""

    def _update_banner(self):
        """정상일 때는 아무 글자도 안 보이고, 이상이 있을 때만 한 줄 경고가 나온다"""
        warn = False
        if self.edit_mode:
            txt, bg, fg = "자리 편집 중 — 이름을 끌어서 옮기세요 (끼워 넣기, Ctrl=교환). 끝나면 '자리 확정'", "#dbeafe", "#1d4ed8"
        elif self.entry and self.entry.get("confirmed"):
            un = self.entry["blocks"]["미배치"]["n"]
            parts = [self._perm_note()] if self._perm_note() else []
            if un:
                parts.append(f"⚠ 미배치 {un}명 (자리 편집에서 배치하세요)")
            txt, bg, fg = "  ·  ".join(parts), "#fff7ed", "#c2410c"
            warn = bool(un)
            if not warn:
                bg, fg = BG_APP, TEXT_SECONDARY
        elif self.entry:
            txt, bg, fg = "⚠ 자리 미확정 — '자리 편집'에서 자리를 정하고 '자리 확정'을 눌러주세요", "#fff7ed", "#c2410c"
        else:
            txt, bg, fg = "", BG_APP, TEXT_SECONDARY
        late = (self.entry or {}).get("late_count", 0)
        if late and not self.edit_mode:
            txt = f"✎ 부서확인 이후 수정 {late}건 (행에 마우스를 올려 보세요)" + (("  ·  " + txt) if txt else "")
            bg, fg = "#fff7ed", "#c2410c"
        miss = (self.entry or {}).get("missing_self", 0)
        if miss and not self.edit_mode:
            txt = f"● 본인확인 안 한 사람 {miss}명" + (("  ·  " + txt) if txt else "")
            bg, fg = "#fff7ed", "#c2410c"
        self.banner_var.set(txt)
        self.banner.configure(bg=bg, fg=fg)
        if txt:
            if not self.banner.winfo_ismapped():
                self.banner.pack(side="left", padx=(10, 0))
        else:
            self.banner.pack_forget()

    def _locked(self) -> bool:
        if EDIT_LIMIT_DAYS is None or not self.loaded_date:
            return False
        try:
            d = datetime.strptime(self.loaded_date, "%Y-%m-%d").date()
        except ValueError:
            return False
        return (datetime.now().date() - d).days > EDIT_LIMIT_DAYS

    def edit_state_text(self) -> str:
        if self.can_edit_fn and not self.can_edit_fn():
            return "수정 권한이 없어 조회만 가능합니다."
        if self._locked():
            return f"{EDIT_LIMIT_DAYS}일이 지난 날짜라 수정할 수 없습니다."
        return "근무시간·연장·내용 칸을 클릭하면 수정 (비콘 시간은 수정 불가)"

    # ── 크기 ──────────────────────────────────────────────
    def _s(self, v):
        return v * self.k

    def _f(self, size, bold=False):
        sz = max(7, int(round(size * self.k)))
        return (self.F, sz, "bold") if bold else (self.F, sz)

    def _on_resize(self, event):
        if self._resize_job:
            self.after_cancel(self._resize_job)
        self._resize_job = self.after(80, lambda w=event.width: self._apply_scale(w))

    def _apply_scale(self, width):
        self._resize_job = None
        base_total = 2 * sum(self.BASE) + 2 * 12
        k = max(0.55, min(1.5, (width - 6) / base_total))
        if abs(k - self.k) > 0.01:
            self.k = k
            self._close_editor()
            self._draw()

    # ── 그리기 ────────────────────────────────────────────
    def _draw(self):
        c = self.canvas
        c.delete("all")
        self._cells, self._slots, self._late_rects = [], [], []
        L, T = self._s(12), self._s(8)
        widths = [self._s(w) for w in self.BASE]
        H = sum(widths)
        ROW_H, BAR_H, HDR_H = self._s(46), self._s(26), self._s(24)
        e = self.entry
        title = (e or {}).get("title", "")
        c.create_text(L + H / 2, T + self._s(36), text=f"{title} 근태 현황" if title else "근태 현황", font=self._f(22, True))
        c.create_text(L + 4, T + self._s(92), text=date_title(self.loaded_date) if self.loaded_date else "",
                      font=self._f(12, True), anchor="w")

        ap = (e or {}).get("approvals") or {"tam": [], "mid": [], "boss": None}
        boxes = [("담당", ap["tam"])]
        if ap["mid"]:
            boxes.append(("", ap["mid"]))
        boxes.append(("부서장", [ap["boss"]] if ap["boss"] else []))
        bx2 = L + 2 * H
        bx1 = bx2 - self._s(30 + 90 * len(boxes))
        c.create_rectangle(bx1, T, bx2, T + self._s(96), outline="#111", width=2)
        c.create_line(bx1 + self._s(30), T, bx1 + self._s(30), T + self._s(96))
        c.create_text(bx1 + self._s(15), T + self._s(48), text="결\n재", font=self._f(10, True), justify="center")
        c.create_line(bx1 + self._s(30), T + self._s(26), bx2, T + self._s(26))
        for i, (name, names) in enumerate(boxes):
            x = bx1 + self._s(30) + i * self._s(90)
            if i:
                c.create_line(x, T, x, T + self._s(96))
            c.create_text(x + self._s(45), T + self._s(13), text=name, font=self._f(9, True))
            n = len(names)
            if n:
                fs = 11 if n <= 2 else (9 if n == 3 else 8)
                step = min(self._s(20), self._s(70) / n)
                y0 = T + self._s(26) + (self._s(70) - step * n) / 2 + step / 2
                for j, nm in enumerate(names):
                    c.create_text(x + self._s(45), y0 + j * step, text=f"{nm} ✔", font=self._f(fs, True), fill="#166534")

        y = T + self._s(108)
        if not e:
            c.configure(scrollregion=(0, 0, 2 * H + 2 * L, y))
            return
        blocks = e["blocks"]
        editable_ok = bool(self.can_edit_fn is None or self.can_edit_fn()) and not self._locked() and not self.edit_mode
        for ltitle, lb, rtitle, rb in sheet_tiers(blocks, self.edit_mode):
            n = sheet_tier_rows(blocks, lb, rb)
            for half, (ttl, blk) in enumerate(((ltitle, lb), (rtitle, rb))):
                x0 = L + half * H
                c.create_rectangle(x0, y, x0 + H, y + BAR_H, fill="#d9d9d9", outline="#555")
                c.create_text(x0 + H / 2, y + BAR_H / 2, text=ttl, font=self._f(11, True))
                x = x0
                for wi, label in enumerate(self.LABELS):
                    w = widths[wi]
                    c.create_rectangle(x, y + BAR_H, x + w, y + BAR_H + HDR_H, fill="#ececec", outline="#888")
                    c.create_text(x + w / 2, y + BAR_H + HDR_H / 2, text=label, font=self._f(10, True))
                    x += w
                ry = y + BAR_H + HDR_H
                for k in range(n):
                    row = None
                    if blk and k < len(blocks[blk]["rows"]) and k < blocks[blk]["n"]:
                        row = blocks[blk]["rows"][k]
                    x = x0
                    for wi, key in enumerate(self.KEYS):
                        w = widths[wi]
                        rect = (x, ry, x + w, ry + ROW_H)
                        pend = bool(row and key in row.get("_pcols", ()))
                        hl = bool(row and key == "name" and self.highlight_emp_no and
                                  str(row.get("emp_no", "")).strip() == str(self.highlight_emp_no))
                        late = bool(row and row.get("late") and key in ("time", "ot", "note"))
                        need = bool(row and key == "sign" and row.get("need_self"))
                        c.create_rectangle(*rect, fill="#fef9c3" if pend else ("#dbeafe" if hl else ("#fee2e2" if need else "")),
                                           outline="#f97316" if late else "#a3a3a3", width=2 if late else 1)
                        if row and (row.get("late") or (key == "time" and row.get("bc_info"))):
                            tip = [t for t in (row.get("late_info") if row.get("late") else "",
                                               row.get("bc_info") if key == "time" else "") if t]
                            self._late_rects.append({"rect": rect, "text": "\n".join(tip)})
                        if row:
                            self._draw_cell(key, row, rect)
                            if key in ("time", "ot", "note") and editable_ok and row.get("schedule_id") is not None:
                                self._cells.append({"rect": rect, "kind": key, "row": row})
                        if key == "name" and blk:
                            self._slots.append({"rect": rect, "block": blk, "idx": k, "row": row})
                        x += w
                    ry += ROW_H
                c.create_rectangle(x0, y, x0 + H, ry, outline="#111", width=2)
            y = y + BAR_H + HDR_H + n * ROW_H + self._s(10)

        y += self._s(4)
        for t in SHEET_NOTES:
            c.create_text(L + 4, y, text=t, font=self._f(9), anchor="w")
            y += self._s(20)
        c.create_text(L + 2 * H - 2, y - self._s(40), text="신대양제지반월(주)", font=self._f(15, True), fill="#1f4e9e", anchor="e")
        c.configure(scrollregion=(0, 0, L * 2 + 2 * H, y + self._s(12)))

    def _draw_cell(self, key, row, rect):
        c = self.canvas
        x1, y1, x2, y2 = rect
        cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
        if key == "name":
            c.create_text(cx, cy, text=row.get("name", ""), font=self._f(12, True))
            if row.get("late"):
                c.create_text(x1 + self._s(4), y1 + self._s(3), text="✎", font=self._f(10, True), fill="#dc2626", anchor="nw")
            if row.get("warn"):
                c.create_text(x2 - self._s(4), y1 + self._s(3), text="⚠", font=self._f(9, True), fill="#ea580c", anchor="ne")
        elif key == "time":
            top, bottom = sheet_time_lines(row)
            if top:
                c.create_text(cx, y1 + (y2 - y1) * 0.30, text=top, font=self._f(12, True), fill="#1d4ed8")
                self._draw_beacon_line(row, cx, y1 + (y2 - y1) * 0.74)
            else:
                self._draw_beacon_line(row, cx, y1 + (y2 - y1) * 0.70)
        elif key == "ot":
            ot = row.get("overtime", "-")
            if ot != "-":
                c.create_text(cx, cy, text=ot, font=self._f(11))
        elif key == "note":
            if row.get("note_raw"):
                self._draw_note_fit(row["note_raw"], cx, cy, (x2 - x1) - 8, (y2 - y1) - 4)
        elif key == "sign":
            if row.get("dept_confirm") == "완료":
                c.create_text(cx, cy, text=CONFIRM_TEXT, font=self._f(10, True), fill="#15803d")
            elif row.get("need_self"):
                c.create_text(cx, cy, text="미확인", font=self._f(9, True), fill="#b91c1c")

    def _draw_note_fit(self, text, cx, cy, width, height):
        """내용이 칸보다 길면 글씨를 한 단계씩 줄여 칸 안에 맞춘다 (최소 크기에서도 넘치면 끝을 …로 줄임)"""
        c = self.canvas
        size = max(6, int(round(9 * self.k)))
        minimum = max(5, int(round(6 * self.k)))
        text = text.strip()
        item = c.create_text(cx, cy, text=text, font=(self.F, size), width=width, justify="center")

        def over():
            b = c.bbox(item)
            return bool(b) and (b[3] - b[1]) > height

        while over() and size > minimum:
            size -= 1
            c.itemconfigure(item, font=(self.F, size))
        if over():
            t = text
            while len(t) > 1 and over():
                t = t[:-1].rstrip()
                c.itemconfigure(item, text=t + "…")

    def _draw_beacon_line(self, row, cx, cy):
        """비콘 출퇴근 한 줄. 수정출퇴근 기준 규칙에 걸린 쪽(출근/퇴근)은 빨간 굵은 글씨"""
        from tkinter import font as tkfont
        ci, co = row.get("check_in", "-"), row.get("check_out", "-")
        bad_in, bad_out = bool(row.get("bc_in_bad")), bool(row.get("bc_out_bad"))
        a = "" if ci in ("-", "", None) else ci
        b = "" if co in ("-", "", None) else co
        if not a and bad_in:
            a = "--:--"
        if not b and bad_out:
            b = "--:--"
        if not a and not b:
            return
        fsz = self._f(9)
        f = tkfont.Font(family=fsz[0], size=fsz[1])
        wa, wt, wb = f.measure(a), f.measure("~"), f.measure(b)
        x = cx - (wa + wt + wb) / 2
        pieces = ((a, wa, bad_in), ("~", wt, False), (b, wb, bad_out))
        for text, w, bad in pieces:
            if text:
                self.canvas.create_text(x, cy, text=text, font=(fsz[0], fsz[1], "bold") if bad else fsz,
                                        fill="#dc2626" if bad else "#6b7280", anchor="w")
            x += w

    # ── 마우스 ────────────────────────────────────────────
    def _xy(self, event):
        return self.canvas.canvasx(event.x), self.canvas.canvasy(event.y)

    @staticmethod
    def _hit(items, cx, cy):
        for it in items:
            x1, y1, x2, y2 = it["rect"]
            if x1 <= cx <= x2 and y1 <= cy <= y2:
                return it
        return None

    def _show_tip(self, text, event):
        if not hasattr(self, "_tip"):
            self._tip = tk.Label(self.canvas, bg="#fffbeb", fg="#9a3412", bd=1, relief="solid",
                                 font=(self.F, 9), padx=6, pady=2)
        if text:
            self._tip.configure(text=text, justify="left", wraplength=520)
            self._tip.place(x=min(event.x + 14, max(10, self.canvas.winfo_width() - 540)), y=event.y + 16)
        else:
            self._tip.place_forget()

    def _on_motion(self, event):
        cx, cy = self._xy(event)
        hit = self._hit(self._late_rects, cx, cy) if self._late_rects else None
        self._show_tip(hit["text"] if hit else "", event)
        if self._hit(self._cells, cx, cy):
            self.canvas.configure(cursor="hand2")
        else:
            s = self._hit(self._slots, cx, cy)
            self.canvas.configure(cursor="fleur" if (self.edit_mode and s and s["row"] is not None) else "")

    def _close_editor(self):
        if self._editor is not None:
            try:
                self._editor.destroy()
            except tk.TclError:
                pass
            self._editor = None
        self._editor_commit = None

    def commit_editor(self):
        """열려 있는 입력창의 값을 반영하고 닫음 (엔터와 같은 효과)"""
        fn = self._editor_commit
        if fn is not None:
            fn()
        else:
            self._close_editor()

    def _on_press(self, event):
        self._press_serial = getattr(event, "serial", None)  # 같은 클릭을 전역 처리(_commit_on_press)가 다시 건드리지 않도록
        self.commit_editor()
        cx, cy = self._xy(event)
        if self.edit_mode:
            s = self._hit(self._slots, cx, cy)
            if s and s["row"] is not None:
                self._drag = {"src": s, "x": event.x, "y": event.y, "active": False}
            return
        cell = self._hit(self._cells, cx, cy)
        if cell:
            if cell["kind"] == "time":
                self._edit_time(cell)
            else:
                self._edit_inline(cell)

    def _on_drag(self, event):
        d = self._drag
        if not d:
            return
        if not d["active"] and abs(event.x - d["x"]) + abs(event.y - d["y"]) < 8:
            return
        d["active"] = True
        cx, cy = self._xy(event)
        c = self.canvas
        c.delete("ghost")
        t = self._hit(self._slots, cx, cy)
        if t:
            x1, y1, x2, y2 = t["rect"]
            c.create_rectangle(x1, y1, x2, y2, outline="#2563eb", width=3, tags="ghost")
        c.create_text(cx + 14, cy - 10, text=d["src"]["row"].get("name", ""), font=self._f(12, True),
                      fill="#2563eb", anchor="w", tags="ghost")

    def _on_release(self, event):
        d, self._drag = self._drag, None
        if not d or not d["active"]:
            return
        self.canvas.delete("ghost")
        cx, cy = self._xy(event)
        t = self._hit(self._slots, cx, cy)
        src = d["src"]
        if not t or (t["block"] == src["block"] and t["idx"] == src["idx"]):
            return
        a, b = self.work[src["block"]], self.work[t["block"]]
        while len(a) <= src["idx"]:
            a.append("")
        while len(b) <= t["idx"]:
            b.append("")
        if event.state & 0x4:  # Ctrl: 서로 교환
            a[src["idx"]], b[t["idx"]] = b[t["idx"]], a[src["idx"]]
        else:  # 끼워 넣기: 원래 줄은 비우고, 놓은 줄에 넣으며 아래 사람들은 빈 줄을 만날 때까지 한 칸씩 밀기
            moving = a[src["idx"]]
            a[src["idx"]] = ""
            di = t["idx"]
            if b[di]:
                j = di
                while j < len(b) and b[j]:
                    j += 1
                if j == len(b):
                    b.append("")
                for k in range(j, di, -1):
                    b[k] = b[k - 1]
            b[di] = moving
        self._rebuild_blocks()
        self._draw()

    # ── 클릭 수정 ─────────────────────────────────────────
    def _mark(self, row, kind):
        row.setdefault("_pcols", set()).add(kind)
        if self.on_edit:
            self.on_edit(row, kind)
        self._draw()

    def _edit_inline(self, cell):
        row, kind = cell["row"], cell["kind"]
        x1, y1, x2, y2 = cell["rect"]
        if kind == "ot":
            raw = row.get("overtime_minutes_raw")
            initial = "" if raw in (None, "") else minutes_to_hours_str(raw)
        else:
            initial = row.get("note_raw", "")
        entry = tk.Entry(self.canvas, font=self._f(10), justify="center" if kind == "ot" else "left", relief="solid", bd=1)
        entry.insert(0, initial)
        entry.select_range(0, "end")
        self.canvas.create_window(x1 + 1, y1 + 1, window=entry, anchor="nw", width=(x2 - x1) - 2, height=(y2 - y1) - 2)
        entry.focus_set()
        self._editor = entry
        state = {"done": False}

        def commit(_e=None):
            if state["done"]:
                return
            state["done"] = True
            val = entry.get().strip()
            self._close_editor()
            if kind == "ot":
                try:
                    minutes = hours_str_to_minutes(val)
                except ValueError as err:
                    messagebox.showerror(APP_TITLE, str(err))
                    return
                if minutes == row.get("overtime_minutes_raw") or (minutes is None and row.get("overtime_minutes_raw") in (None, "")):
                    return
                row["overtime_minutes_raw"] = minutes
                row["overtime"] = minutes_to_hours_str(minutes)
            else:
                if val == row.get("note_raw", ""):
                    return
                row["note_raw"] = val
                row["note"] = val or "-"
            self._mark(row, kind)

        def cancel(_e=None):
            state["done"] = True
            self._close_editor()

        entry.bind("<Return>", commit)
        entry.bind("<FocusOut>", commit)
        entry.bind("<Escape>", cancel)
        self._editor_commit = commit

    def _edit_time(self, cell):
        row = cell["row"]
        top = self.winfo_toplevel()
        dlg = tk.Toplevel(self)
        dlg.title("수정출퇴근")
        dlg.transient(top)
        dlg.configure(bg=BG_CARD, padx=18, pady=14)
        dlg.resizable(False, False)
        _t, beacon = sheet_time_lines(row)
        tk.Label(dlg, text=f"{row.get('name', '')}", font=("맑은 고딕", 12, "bold"), bg=BG_CARD).grid(row=0, column=0, columnspan=2, sticky="w")
        tk.Label(dlg, text=f"비콘 출퇴근  {beacon}", font=("맑은 고딕", 10), bg=BG_CARD, fg=TEXT_SECONDARY).grid(row=1, column=0, columnspan=2, sticky="w", pady=(2, 10))
        tk.Label(dlg, text="수정출근", bg=BG_CARD).grid(row=2, column=0, sticky="w")
        tk.Label(dlg, text="수정퇴근", bg=BG_CARD).grid(row=3, column=0, sticky="w", pady=(6, 0))
        e1, e2 = ttk.Entry(dlg, width=10, justify="center"), ttk.Entry(dlg, width=10, justify="center")
        e1.grid(row=2, column=1, padx=(10, 0))
        e2.grid(row=3, column=1, padx=(10, 0), pady=(6, 0))
        e1.insert(0, "" if row.get("adj_start", "-") == "-" else row["adj_start"])
        e2.insert(0, "" if row.get("adj_end", "-") == "-" else row["adj_end"])
        tk.Label(dlg, text="예: 0800, 1700 (비우면 수정값 삭제)", font=("맑은 고딕", 9), bg=BG_CARD, fg=TEXT_MUTED).grid(row=4, column=0, columnspan=2, sticky="w", pady=(8, 10))

        def ok(_e=None):
            try:
                a, _ = normalize_hhmm(e1.get())
                b, _ = normalize_hhmm(e2.get())
            except ValueError as err:
                messagebox.showerror(APP_TITLE, str(err), parent=dlg)
                return
            if bool(a) != bool(b):
                messagebox.showerror(APP_TITLE, "수정출근·수정퇴근은 둘 다 HHMM 형식(예: 0800, 1700)으로 입력하거나,\n수정값을 지우려면 둘 다 비워야 합니다.", parent=dlg)
                return
            dlg.destroy()
            na, nb = a or "-", b or "-"
            if na == row.get("adj_start", "-") and nb == row.get("adj_end", "-"):
                return
            row["adj_start"], row["adj_end"] = na, nb
            self._mark(row, "time")

        btns = tk.Frame(dlg, bg=BG_CARD)
        btns.grid(row=5, column=0, columnspan=2, sticky="e")
        ttk.Button(btns, text="취소", command=dlg.destroy).pack(side="right")
        ttk.Button(btns, text="확인", command=ok).pack(side="right", padx=(0, 6))
        e1.focus_set()
        dlg.bind("<Return>", ok)
        dlg.bind("<Escape>", lambda ev: dlg.destroy())
        dlg.update_idletasks()
        x = top.winfo_rootx() + max(40, (top.winfo_width() - dlg.winfo_width()) // 3)
        y = top.winfo_rooty() + 200
        dlg.geometry(f"+{x}+{y}")
        dlg.grab_set()


class CardList(tk.Frame):
    """요청 1건을 두 줄 카드로 보여주는 목록.
    Treeview와 같은 이름의 메서드(insert/delete/selection...)를 일부 흉내 내서 RequestTab 코드를 최대한 그대로 쓴다."""

    SEL_BG = "#dbeafe"

    def __init__(self, parent):
        super().__init__(parent, bg=BG_CARD)
        self.canvas = tk.Canvas(self, bg=BG_CARD, highlightthickness=0)
        self.vsb = ttk.Scrollbar(self, orient="vertical", command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=self.vsb.set)
        self.vsb.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)
        self.inner = tk.Frame(self.canvas, bg=BG_CARD)
        self._win = self.canvas.create_window((0, 0), window=self.inner, anchor="nw")
        self.inner.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self.canvas.bind("<Configure>", self._on_canvas_cfg)
        self.canvas.bind("<MouseWheel>", self._wheel)
        self._cards = {}
        self._order = []
        self._sel = None
        self._tag_fg = {}
        self._cb = {}

    def _wheel(self, event):
        if event.delta:
            self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def _on_canvas_cfg(self, event):
        self.canvas.itemconfig(self._win, width=event.width)
        for c in self._cards.values():
            c["line2"].configure(wraplength=max(120, event.width - 28))

    # Treeview 호환 메서드
    def tag_configure(self, tag, foreground=None, **_kw):
        if foreground:
            self._tag_fg[tag] = foreground

    def bind(self, sequence=None, func=None, add=None):
        if sequence in ("<<TreeviewSelect>>", "<Double-1>"):
            self._cb[sequence] = func
        else:
            super().bind(sequence, func, add)

    def get_children(self, *_a):
        return tuple(self._order)

    def delete(self, *iids):
        for iid in iids:
            c = self._cards.pop(iid, None)
            if c:
                c["frame"].destroy()
                c["sep"].destroy()
            if iid in self._order:
                self._order.remove(iid)
        if self._sel not in self._cards:
            self._sel = None

    def selection(self):
        return (self._sel,) if self._sel else ()

    def selection_set(self, iid):
        self._select(iid, fire=False)

    def see(self, iid):
        c = self._cards.get(iid)
        if not c:
            return
        self.update_idletasks()
        total = max(1, self.inner.winfo_height())
        self.canvas.yview_moveto(max(0.0, c["frame"].winfo_y() / total))

    def insert(self, _parent, _index, iid=None, values=(), tags=(), **_kw):
        iid = str(iid)
        v = list(values) + [""] * (10 - len(values))
        _no, requested, emp_no, name, dept, rtype, work_date, content, status, processor = v[:10]
        fg = next((self._tag_fg[t] for t in tags if t in self._tag_fg), TEXT_PRIMARY)

        frame = tk.Frame(self.inner, bg=BG_CARD, padx=10, pady=5)
        frame.pack(fill="x")
        line1 = tk.Frame(frame, bg=BG_CARD)
        line1.pack(fill="x")
        tk.Label(line1, text=name, font=("맑은 고딕", 10, "bold"), bg=BG_CARD, fg=TEXT_PRIMARY).pack(side="left")
        tk.Label(line1, text=f"({emp_no})", font=("맑은 고딕", 9), bg=BG_CARD, fg=TEXT_MUTED).pack(side="left", padx=(3, 8))
        tk.Label(line1, text=rtype, font=("맑은 고딕", 10), bg=BG_CARD, fg=TEXT_PRIMARY).pack(side="left")
        tk.Label(line1, text=f"대상 {work_date}", font=("맑은 고딕", 9), bg=BG_CARD, fg=TEXT_SECONDARY).pack(side="left", padx=(8, 0))
        tk.Label(line1, text=status, font=("맑은 고딕", 10, "bold"), bg=BG_CARD, fg=fg).pack(side="right")

        req_short = str(requested)[5:16] if requested and len(str(requested)) >= 16 else str(requested)
        parts = [f"{req_short} 요청", str(dept)]
        if content and content != "-":
            parts.append(f"사유: {content}")
        if processor and processor != "-":
            parts.append(f"처리자 {processor}")
        line2 = tk.Label(frame, text=" · ".join(parts), font=("맑은 고딕", 9), bg=BG_CARD, fg=TEXT_SECONDARY,
                         anchor="w", justify="left", wraplength=max(120, self.canvas.winfo_width() - 28))
        line2.pack(fill="x")
        tk.Frame(self.inner, bg=BORDER_COLOR, height=1).pack(fill="x")
        sep = self.inner.winfo_children()[-1]

        self._cards[iid] = {"frame": frame, "line2": line2, "sep": sep}
        self._order.append(iid)

        def bind_all(w):
            w.bind("<Button-1>", lambda e, i=iid: self._select(i), add="+")
            w.bind("<Double-1>", lambda e, i=iid: self._double(i), add="+")
            w.bind("<MouseWheel>", self._wheel, add="+")
            for ch in w.winfo_children():
                bind_all(ch)
        bind_all(frame)
        return iid

    def _paint(self, iid, bg):
        c = self._cards.get(iid)
        if not c:
            return

        def rec(w):
            try:
                w.configure(bg=bg)
            except tk.TclError:
                pass
            for ch in w.winfo_children():
                rec(ch)
        rec(c["frame"])

    def _select(self, iid, fire=True):
        if self._sel and self._sel != iid:
            self._paint(self._sel, BG_CARD)
        self._sel = iid
        self._paint(iid, self.SEL_BG)
        cb = self._cb.get("<<TreeviewSelect>>")
        if fire and cb:
            cb(None)

    def _double(self, iid):
        self._select(iid)
        cb = self._cb.get("<Double-1>")
        if cb:
            cb(None)


class MainFrame(tk.Frame):
    def __init__(self, parent, app: App):
        super().__init__(parent, bg=BG_APP)
        self.app = app
        user = app.client.user
        scope = app.client.scope or {}
        option_count = len(scope.get("options") or [])

        # 상단 헤더 카드
        header = tk.Frame(self, bg=BG_CARD, padx=18, pady=12,
                          highlightbackground=BORDER_COLOR, highlightthickness=1)
        header.pack(fill="x")

        tk.Label(header, text=APP_TITLE, font=("맑은 고딕", 14, "bold"),
                 bg=BG_CARD, fg=TEXT_PRIMARY).pack(side="left")
        tk.Label(header, text=APP_VERSION, font=("맑은 고딕", 9),
                 bg=BG_CARD, fg=TEXT_MUTED).pack(side="left", padx=(6, 12), pady=(3, 0))

        info = f"{user.get('department_name', '')} · {user.get('name', '')} {user.get('position', '')}"
        tk.Label(header, text=info, font=("맑은 고딕", 10), bg=BG_CARD, fg=TEXT_SECONDARY).pack(side="left", padx=(4, 10))

        tk.Label(header, text=f"조회 가능 부서 {option_count}개",
                 font=("맑은 고딕", 9, "bold"), bg=ACCENT_BLUE_BG, fg=ACCENT_BLUE_DARK,
                 padx=10, pady=3).pack(side="left")

        self.pending_badge_var = tk.StringVar(value="미승인 요청 조회 중...")
        self.pending_badge = tk.Label(
            header, textvariable=self.pending_badge_var, font=("맑은 고딕", 9, "bold"),
            bg="#fef2f2", fg="#b91c1c", padx=10, pady=3,
        )
        self.pending_badge.pack(side="left", padx=(8, 0))
        self.pending_badge.configure(cursor="hand2")
        self.pending_badge.bind("<Button-1>", lambda e: self.request_tab.show_pending_only())

        ttk.Button(header, text="로그아웃", command=self.logout).pack(side="right")
        ttk.Button(header, text="교대 캘린더", command=self.open_shift_calendar).pack(side="right", padx=(0, 6))

        # 좌우 분할 영역
        paned = ttk.PanedWindow(self, orient="horizontal")
        paned.pack(fill="both", expand=True, padx=12, pady=12)

        left_wrap = tk.Frame(paned, bg=BG_APP)
        right_wrap = tk.Frame(paned, bg=BG_APP)
        paned.add(left_wrap, weight=6)
        paned.add(right_wrap, weight=4)

        self.report_tab = ReportTab(left_wrap, app, on_scope_change=self._on_report_scope_change)
        self.report_tab.pack(fill="both", expand=True, padx=(0, 6))

        self.request_tab = RequestTab(
            right_wrap, app, on_pending_change=self.set_pending_count, on_jump=self.jump_to_report
        )
        self.request_tab.pack(fill="both", expand=True, padx=(6, 0))
        self.master_tab = MasterTab(left_wrap, app)
        self.master_tab.on_list_change = self.request_tab.refresh_if_interest
        self.report_tab.on_fav_change = self.request_tab.refresh_if_interest
        self._master_on = False
        self.master_btn = ttk.Button(header, text="마스터 목록", command=self.toggle_master)
        self.master_btn.pack(side="right", padx=(0, 6))
        self.after(250, self.align_columns)

    def toggle_master(self):
        rt, mt = self.report_tab, self.master_tab
        if not self._master_on:
            if rt.sheet.edit_mode:
                messagebox.showinfo(APP_TITLE, "자리 편집 중입니다. '자리 확정'을 누른 뒤 이동하세요.")
                return
            if rt.pending_edits:
                if not messagebox.askyesno(APP_TITLE, f"저장하지 않은 변경사항이 {len(rt.pending_edits)}건 있습니다.\n"
                                           "이동하면 변경사항이 사라집니다. 계속하시겠습니까?"):
                    return
                rt.pending_edits.clear()
                rt._update_pending_badge()
            rt.pack_forget()
            mt.pack(fill="both", expand=True, padx=(0, 6))
            self._master_on = True
            self.master_btn.configure(text="← 근태현황표")
            mt.date_var.set(rt.date_var.get())
            mt.load()
        else:
            if mt.seat_editing:
                messagebox.showinfo(APP_TITLE, "자리 편집 중입니다. '자리 확정'이나 '취소'를 먼저 눌러 주세요.")
                return
            if not mt.discard_ok("이동"):
                return
            mt.pack_forget()
            rt.pack(fill="both", expand=True, padx=(0, 6))
            self._master_on = False
            self.master_btn.configure(text="마스터 목록")
            self.after(50, self.align_columns)

    def align_columns(self):
        """왼쪽 표(흰 배경)와 오른쪽 요청 목록이 같은 높이에서 시작하도록 위쪽 카드/안내 줄 높이를 맞춘다"""
        try:
            L, R = self.report_tab, self.request_tab
            for card in (L.toolbar_card, R.toolbar_card):
                card.configure(pady=10)
            for f in (L.sheet.top_bar, R.hint_row):  # 다시 호출해도 같은 결과가 나오도록 먼저 원래 크기로
                f.pack_propagate(True)
                f.configure(height=1)
            self.update_idletasks()
            lh, rh = L.toolbar_card.winfo_reqheight(), R.toolbar_card.winfo_reqheight()
            H = max(lh, rh)
            for card, h in ((L.toolbar_card, lh), (R.toolbar_card, rh)):
                if h < H:
                    card.configure(pady=10 + (H - h) // 2)
            bar, hint = L.sheet.top_bar, R.hint_row
            T = max(bar.winfo_reqheight(), hint.winfo_reqheight())
            for f in (bar, hint):
                f.configure(height=T)
                f.pack_propagate(False)
        except tk.TclError:
            pass

    def _on_report_scope_change(self, option: dict):
        # 왼쪽(일일 근태보고서)에서 조회범위를 바꾸면 오른쪽(요청관리)도 같은 범위로 맞춘다
        # (범위 드롭다운이 좌우에 따로 있어서 헷갈린다는 피드백 반영 — 2026-12-21)
        self.request_tab.set_scope(option)

    def jump_to_report(self, work_date: str, emp_no: str, opt: dict = None):
        if self._master_on:  # 마스터 화면이 열려 있으면 먼저 근태현황표로 돌아간다
            self.toggle_master()
            if self._master_on:
                return
        rt = self.report_tab
        if rt.pending_edits:
            if not messagebox.askyesno(
                APP_TITLE,
                f"저장하지 않은 변경사항이 {len(rt.pending_edits)}건 있습니다.\n"
                "이동하면 변경사항이 사라집니다. 계속하시겠습니까?",
            ):
                return
            rt.pending_edits.clear()
            rt._update_pending_badge()
        label = (opt or {}).get("label")
        if label and label != rt.scope_var.get() and label in rt._scope_labels():
            rt.scope_var.set(label)  # 요청이 속한 조회범위로 맞춰서 이동 (관심 목록 보기에서 다른 부서 요청일 때)
            rt._refresh_scope_combo()
        rt.date_var.set(work_date)
        rt.highlight_emp_no = str(emp_no).strip() if emp_no else None
        rt.load_report()

    def set_pending_count(self, n: int):
        if n > 0:
            self.pending_badge_var.set(f"미승인 요청 {n}건")
            self.pending_badge.configure(bg="#fef2f2", fg="#b91c1c")
        else:
            self.pending_badge_var.set("● 미승인 요청 없음")
            self.pending_badge.configure(bg="#ecfdf5", fg="#047857")

    def logout(self):
        if messagebox.askyesno(APP_TITLE, "로그아웃하시겠습니까?"):
            self.app.client = WorksAdminClient()
            self.app.show_login()

    def open_shift_calendar(self):
        ShiftCalendarWindow(self, self.app)



class GroupGridPanel(tk.Frame):
    COLUMNS = (
        ("name", "이름", 82),
        ("worked", "출퇴근", 112),
        ("adj_start", "수정출근", 76),
        ("adj_end", "수정퇴근", 76),
        ("overtime", "연장(h)", 64),
        ("note", "내용", 130),
        ("dept_confirm", "본인확인", 72),
    )
    EDITABLE_COLS = {"adj_start", "adj_end", "overtime", "note"}
    MAX_VISIBLE_ROWS = 12

    def __init__(self, parent, title: str, on_field_edit=None, can_edit_fn=None):
        super().__init__(parent, bg=BG_CARD, highlightbackground=BORDER_COLOR, highlightthickness=1)
        self.title = title
        self.on_field_edit = on_field_edit
        self.can_edit_fn = can_edit_fn
        self._row_map = {}
        self._editor = None

        top = tk.Frame(self, bg=BG_SUBTLE, padx=12, pady=6)
        top.pack(fill="x")
        tk.Label(top, text=title, font=("맑은 고딕", 10, "bold"), bg=BG_SUBTLE, fg=TEXT_PRIMARY).pack(side="left")
        self.meta_var = tk.StringVar(value="0명")
        tk.Label(top, textvariable=self.meta_var, font=("맑은 고딕", 9), bg=BG_SUBTLE, fg=TEXT_SECONDARY).pack(side="right")

        table_wrap = tk.Frame(self, bg=BG_CARD)
        table_wrap.pack(fill="x", padx=4, pady=(0, 4))

        col_ids = [c[0] for c in self.COLUMNS]
        # 초기 height=1로 작게 시작하고, set_rows()에서 실제 인원 수만큼 동적 조절
        self.tree = ttk.Treeview(table_wrap, columns=col_ids, show="headings", selectmode="browse", height=1)
        for cid, label, width in self.COLUMNS:
            self.tree.heading(cid, text=label)
            self.tree.column(cid, width=width, anchor="center", stretch=True)

        self.vsb = ttk.Scrollbar(table_wrap, orient="vertical", command=self.tree.yview)
        self.hsb = ttk.Scrollbar(table_wrap, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=self.vsb.set, xscrollcommand=self.hsb.set)
        self.tree.grid(row=0, column=0, sticky="nsew")
        table_wrap.columnconfigure(0, weight=1)

        for status, color in STATUS_COLORS.items():
            self.tree.tag_configure(status, foreground=color)
        self.tree.tag_configure("pending", background="#fef9c3")
        self.tree.tag_configure("highlight", background="#dbeafe")

        self.tree.bind("<ButtonRelease-1>", self._on_cell_click)

    def _close_editor(self):
        if self._editor is not None:
            self._editor.destroy()
            self._editor = None

    def _on_cell_click(self, event):
        self._close_editor()
        if not self.on_field_edit:
            return
        if self.can_edit_fn and not self.can_edit_fn():
            return

        col_id = self.tree.identify_column(event.x)
        row_id = self.tree.identify_row(event.y)
        if not row_id or not col_id:
            return
        try:
            col_index = int(col_id.replace("#", "")) - 1
        except ValueError:
            return
        if col_index < 0 or col_index >= len(self.COLUMNS):
            return
        col_key = self.COLUMNS[col_index][0]
        if col_key not in self.EDITABLE_COLS:
            return

        bbox = self.tree.bbox(row_id, col_id)
        if not bbox:
            return
        x, y, w, h = bbox
        row_data = self._row_map.get(row_id)
        if not row_data:
            return

        if col_key == "note":
            initial = row_data.get("note_raw", "")
        elif col_key == "overtime":
            raw_min = row_data.get("overtime_minutes_raw")
            initial = "" if raw_min in (None, "") else minutes_to_hours_str(raw_min)
        else:
            initial = row_data.get(col_key, "")

        entry = ttk.Entry(self.tree, font=("맑은 고딕", 10), justify="center" if col_key != "note" else "left")
        entry.place(x=x, y=y, width=w, height=h)
        entry.insert(0, "" if initial == "-" else initial)
        entry.select_range(0, "end")
        entry.focus_set()
        self._editor = entry

        finished = {"done": False}

        def commit(_e=None):
            if finished["done"]:
                return
            finished["done"] = True
            val = entry.get().strip()
            self._close_editor()

            if col_key in ("adj_start", "adj_end"):
                try:
                    hhmm, _api = normalize_hhmm(val)
                except ValueError as err:
                    messagebox.showerror(APP_TITLE, str(err))
                    return
                display = hhmm or "-"
            elif col_key == "overtime":
                try:
                    minutes = hours_str_to_minutes(val)
                except ValueError as err:
                    messagebox.showerror(APP_TITLE, str(err))
                    return
                display = minutes_to_hours_str(minutes)
            else:
                display = val or "-"

            if display == row_data.get(col_key, "-"):
                return

            row_data[col_key] = display
            if col_key == "note":
                row_data["note_raw"] = val
            elif col_key == "overtime":
                row_data["overtime_minutes_raw"] = minutes

            self.tree.set(row_id, col_key, display)
            tags = [t for t in self.tree.item(row_id, "tags") if t]
            if "pending" not in tags:
                tags.append("pending")
            self.tree.item(row_id, tags=tags)

            if self.on_field_edit:
                self.on_field_edit(row_data, col_key)

        def cancel(_e=None):
            finished["done"] = True
            self._close_editor()

        entry.bind("<Return>", commit)
        entry.bind("<FocusOut>", commit)
        entry.bind("<Escape>", cancel)

    def set_rows(self, rows: list, highlight_emp_no: str = None):
        self._close_editor()
        self.tree.delete(*self.tree.get_children())
        self._row_map.clear()
        confirmed = 0
        highlighted_iid = None
        for row in rows:
            if row.get("dept_confirm") == "완료":
                confirmed += 1
            values = [row.get(c[0], "") for c in self.COLUMNS]
            tag = row.get("status", "")
            tags = [tag] if tag in STATUS_COLORS else []
            is_hl = bool(highlight_emp_no and str(row.get("emp_no", "")).strip() == highlight_emp_no)
            if is_hl:
                tags.append("highlight")
            iid = self.tree.insert("", "end", values=values, tags=tuple(tags))
            self._row_map[iid] = row
            if is_hl:
                highlighted_iid = iid

        if highlighted_iid:
            self.tree.selection_set(highlighted_iid)
            self.tree.see(highlighted_iid)

        count = len(rows)
        self.meta_var.set(f"{count}명 · 확인 {confirmed}/{count}")

        # 실제 인원 수에 맞춰 세로 높이 동적 조절 (0명일 땐 1줄 높이로 컴팩트하게 유지)
        visible_rows = max(1, min(count, self.MAX_VISIBLE_ROWS))
        self.tree.configure(height=visible_rows)

        # 최대 줄 수를 넘을 때만 세로 스크롤바 표시
        if count > self.MAX_VISIBLE_ROWS:
            self.vsb.grid(row=0, column=1, sticky="ns")
        else:
            self.vsb.grid_forget()
        return highlighted_iid is not None


class ReportTab(tk.Frame):
    def __init__(self, parent, app: App, on_scope_change=None):
        super().__init__(parent, bg=BG_APP)
        self.app = app
        self.on_scope_change = on_scope_change
        self.raw_rows = []
        self.pending_edits = {}
        self.confirmation_history = []
        self.highlight_emp_no = None
        self.last_data = None
        self.loaded_date = ""
        self.loaded_dept_id = None
        self._info_text = ""
        scope = app.client.scope or {}
        self.scope_options = scope.get("options") or []
        default_label = scope.get("default_label")
        self._fixed_scope = False
        if FIXED_DEPARTMENT_ID:
            fixed_opt = next((o for o in self.scope_options if o["department_id"] == str(FIXED_DEPARTMENT_ID)), None)
            if fixed_opt:
                self.scope_options = [fixed_opt]
                default_label = fixed_opt["label"]
                self._fixed_scope = True

        # 섹션 타이틀
        tk.Label(self, text="근태현황표", font=("맑은 고딕", 11, "bold"),
                 bg=BG_APP, fg=TEXT_PRIMARY).pack(anchor="w", pady=(0, 6))

        # 상단 툴바 카드 (grid로 왼쪽 기준선 완벽 정렬)
        toolbar_card = tk.Frame(self, bg=BG_CARD, padx=12, pady=10,
                                highlightbackground=BORDER_COLOR, highlightthickness=1)
        toolbar_card.pack(fill="x", pady=(0, 6))

        # Row 0: 조회일자 | 날짜 | 전일 오늘 다음날 | 조회범위 | 드롭다운
        tk.Label(toolbar_card, text="조회일자", bg=BG_CARD, fg=TEXT_SECONDARY,
                 font=("맑은 고딕", 10, "bold"), anchor="w").grid(row=0, column=0, sticky="w", padx=(0, 6), pady=(0, 6))
        self.date_var = tk.StringVar(value=datetime.now().strftime("%Y-%m-%d"))
        DatePickerField(toolbar_card, self.date_var, width=11, on_change=self._guarded_load_report).grid(
            row=0, column=1, sticky="w", padx=(0, 6), pady=(0, 6)
        )

        day_btns = tk.Frame(toolbar_card, bg=BG_CARD)
        day_btns.grid(row=0, column=2, sticky="w", padx=(0, 12), pady=(0, 6))
        ttk.Button(day_btns, text="전일", width=5, command=lambda: self.shift_date(-1)).pack(side="left")
        ttk.Button(day_btns, text="오늘", width=5, command=self.set_today).pack(side="left", padx=(3, 0))
        ttk.Button(day_btns, text="다음날", width=6, command=lambda: self.shift_date(1)).pack(side="left", padx=(3, 0))

        # Row 1: 조회범위 | 드롭다운 | 조회버튼 | 우측 액션 버튼
        # (검색창은 제거 — 어차피 조회범위로 인원을 좁혀서 보기 때문에 불필요함)
        tk.Label(toolbar_card, text="조회범위", bg=BG_CARD, fg=TEXT_SECONDARY,
                 font=("맑은 고딕", 10, "bold"), anchor="w").grid(row=1, column=0, sticky="w", padx=(0, 6))
        labels = [o["label"] for o in self.scope_options] or ["내 부서"]
        self.scope_var = tk.StringVar(value=default_label if default_label in labels else labels[0])
        self.scope_disp_var = tk.StringVar()  # 콤보에 보이는 글자(즐겨찾기는 앞에 ★). 실제 값은 scope_var(별표 없는 이름)
        scope_box = tk.Frame(toolbar_card, bg=BG_CARD)
        scope_box.grid(row=1, column=1, sticky="w", padx=(0, 6))
        self.scope_combo = ttk.Combobox(scope_box, textvariable=self.scope_disp_var, width=16, state="readonly")
        self.scope_combo.pack(side="left")
        search_box = tk.Frame(toolbar_card, bg=BG_CARD)  # 조회 버튼 + ★ (★를 콤보 옆에 두면 열이 넓어져 전일/오늘/다음날이 밀림)
        search_box.grid(row=1, column=2, sticky="w")
        self.fav_btn = ttk.Button(search_box, text="☆", width=3, command=self._toggle_favorite_scope)
        self.scope_combo.bind("<<ComboboxSelected>>", lambda e: self._on_scope_combo())
        self._refresh_scope_combo()
        if self._fixed_scope:
            self.scope_combo.configure(state="disabled")
            self.fav_btn.state(["disabled"])

        search_btn = ttk.Button(search_box, text="조회", command=self._guarded_load_report)
        if HAS_SV_TTK:
            search_btn.configure(style="Accent.TButton")
        search_btn.pack(side="left")
        self.fav_btn.pack(side="left", padx=(6, 0))

        actions = tk.Frame(toolbar_card, bg=BG_CARD)
        actions.grid(row=0, column=3, rowspan=2, sticky="e")
        self.seat_btn = ttk.Button(actions, text="자리 편집", width=13, command=self.start_seat_edit)
        self.seat_btn.grid(row=0, column=0, padx=(0, 6), pady=(0, 6))
        self.pdf_btn = ttk.Button(actions, text="PDF 저장", width=11, command=self.save_pdf)
        self.pdf_btn.grid(row=0, column=1, pady=(0, 6))
        self.save_btn = ttk.Button(actions, text="변경사항 저장", width=13, command=self.do_save_pending)
        if HAS_SV_TTK:
            self.save_btn.configure(style="Accent.TButton")
        self.save_btn.grid(row=1, column=0, columnspan=2, sticky="ew")
        self.save_btn.state(["disabled"])
        self._can_confirm = can_approve_or_confirm(self.app.client.user)

        toolbar_card.columnconfigure(3, weight=1)

        self.info_var = tk.StringVar(value="조회된 데이터가 없습니다.")
        self.toolbar_card = toolbar_card

        # 근태현황표 (출력 양식 모양, 클릭 수정 / 자리 이동)
        self.sheet = StatusSheetPanel(
            self, on_edit=self.on_field_edit,
            can_edit_fn=lambda: can_edit_adjustment(self.app.client.user),
            on_confirm=self.do_department_confirm, info_var=self.info_var,
        )
        self.sheet.pack(fill="both", expand=True)
        self._scroll_wrap = self.sheet
        # 입력 중에 다른 버튼 등을 누르면 입력값을 먼저 반영 (엔터 없이도 사라지지 않게)
        self.winfo_toplevel().bind_all("<ButtonPress-1>", self._commit_on_press, add="+")
        self.save_btn.bind("<ButtonPress-1>", self._commit_on_press, add="+")
        self.confirm_btn = self.sheet.confirm_btn
        if not self._can_confirm:
            self.confirm_btn.state(["disabled"])

        self.after(200, self.load_report)

    # ── 근태현황표: 엑셀 출력 / 자리 초기화 ─────────────────────
    def _sheet_entry(self):
        if not self.last_data:
            return None
        return sheet_entry(self.last_data, self.loaded_date, self.loaded_dept_id)

    def _set_seat_edit_ui(self, on: bool):
        if on:
            self.seat_btn.configure(text="자리 확정", command=self.confirm_seats)
            if HAS_SV_TTK:
                self.seat_btn.configure(style="Accent.TButton")
            for b in (self.save_btn, self.pdf_btn, self.confirm_btn):
                b.state(["disabled"])
        else:
            self.seat_btn.configure(text="자리 편집", command=self.start_seat_edit)
            if HAS_SV_TTK:
                self.seat_btn.configure(style="TButton")
            self.pdf_btn.state(["!disabled"])
            self._update_pending_badge()
            if self._can_confirm:
                self.confirm_btn.state(["!disabled"])

    def start_seat_edit(self):
        if not self.last_data:
            messagebox.showwarning(APP_TITLE, "조회된 데이터가 없습니다.")
            return
        if self.pending_edits:
            messagebox.showwarning(APP_TITLE, "저장하지 않은 변경사항이 있습니다. 먼저 '변경사항 저장'을 눌러주세요.")
            return
        if self.sheet.begin_edit():
            self._set_seat_edit_ui(True)

    def confirm_seats(self):
        """옮긴 게 없어도 지금 자리 그대로 저장(확정)한다"""
        un = self.sheet.unplaced_count()
        if un and not messagebox.askyesno(
                APP_TITLE, f"아직 자리가 없는 사람이 {un}명 있습니다(맨 아래 '미배치').\n"
                           "이대로 확정하면 이 사람들은 계속 '미배치'로 표시됩니다. 확정할까요?"):
            return
        self.sheet.commit_edit()
        self._set_seat_edit_ui(False)
        self.apply_filter()

    def _seat_edit_block(self) -> bool:
        """자리 편집 중에는 조회/날짜·범위 변경을 막고 화면 값을 원래대로 돌린다"""
        if not self.sheet.edit_mode:
            return False
        messagebox.showinfo(APP_TITLE, "자리 편집 중입니다. '자리 확정'을 누른 뒤 조회하세요.")
        if self.loaded_date:
            self.date_var.set(self.loaded_date)
        for o in self.scope_options:
            if str(o["department_id"]) == str(self.loaded_dept_id):
                self.scope_var.set(o["label"])
        self._refresh_scope_combo()
        return True

    def _ask_xlsx_path(self, name_hint: str):
        from tkinter import filedialog
        return filedialog.asksaveasfilename(
            title="엑셀 저장", defaultextension=".xlsx", filetypes=[("Excel", "*.xlsx")],
            initialfile=f"{name_hint}_근태현황_{self.loaded_date.replace('-', '')}.xlsx")

    @staticmethod
    def _need_openpyxl() -> bool:
        try:
            import openpyxl  # noqa: F401
            return True
        except ImportError:
            messagebox.showerror(APP_TITLE, "엑셀 출력에는 openpyxl이 필요합니다.\n명령 프롬프트에서  pip install openpyxl  을 실행한 뒤 다시 시도하세요.")
            return False

    @staticmethod
    def _open_file(path: str):
        try:
            os.startfile(path)  # Windows
        except Exception:
            pass

    def export_current(self):
        entry = self._sheet_entry()
        if not entry:
            messagebox.showwarning(APP_TITLE, "조회된 데이터가 없습니다.")
            return
        if self.pending_edits:
            messagebox.showwarning(APP_TITLE, "저장하지 않은 변경사항이 있습니다. 먼저 '변경사항 저장'을 눌러주세요.")
            return
        if not self._need_openpyxl():
            return
        path = self._ask_xlsx_path(entry["title"] or "근태현황")
        if not path:
            return
        try:
            build_status_workbook([entry], path)
        except Exception as e:
            messagebox.showerror(APP_TITLE, f"엑셀 저장에 실패했습니다.\n{e}")
            return
        messagebox.showinfo(APP_TITLE, f"저장했습니다.\n{path}")
        self._open_file(path)

    def _commit_on_press(self, event):
        ed = getattr(self.sheet, "_editor", None)
        if ed is None or event.widget is ed:
            return
        if getattr(self.sheet, "_press_serial", None) == event.serial:
            return  # 방금 캔버스 클릭으로 새로 열린 입력창 → 닫지 않음
        try:
            if not self.sheet.winfo_exists():
                return
        except tk.TclError:
            return
        self.sheet.commit_editor()

    def save_pdf(self):
        entry = self._sheet_entry()
        if not entry:
            messagebox.showwarning(APP_TITLE, "조회된 데이터가 없습니다.")
            return
        if self.pending_edits:
            messagebox.showwarning(APP_TITLE, "저장하지 않은 변경사항이 있습니다. 먼저 '변경사항 저장'을 눌러주세요.")
            return
        from tkinter import filedialog
        part = re.sub(r'[\\/:*?"<>|]', "", entry.get("title") or self.scope_var.get() or "근태현황").strip()
        pdf_path = filedialog.asksaveasfilename(
            title="PDF 저장", defaultextension=".pdf", filetypes=[("PDF", "*.pdf")],
            initialfile=f"{part}_근태현황_{self.loaded_date}.pdf")
        if not pdf_path:
            return
        import tempfile
        stamp = f"출력 {datetime.now().strftime('%Y-%m-%d %H:%M')} / {(self.app.client.user or {}).get('name', '')}"
        tmp = tempfile.gettempdir()
        day = self.loaded_date.replace("-", "")
        html_pdf = os.path.join(tmp, f"banwol_sheet_pdf_{day}.html")
        html_print = os.path.join(tmp, f"banwol_sheet_print_{day}.html")
        try:
            build_status_html([entry], html_pdf, stamp=stamp, auto_print=False)
        except Exception as e:
            messagebox.showerror(APP_TITLE, f"PDF 양식을 만들지 못했습니다.\n{e}")
            return
        self.pdf_btn.configure(text="변환 중…")
        self.pdf_btn.state(["disabled"])

        result = {}

        def work():
            try:
                result["ok"] = bool(html_to_pdf(html_pdf, pdf_path))
            except Exception:
                result["ok"] = False

        def poll():
            if "ok" in result:
                done(result["ok"])
            else:
                self.after(150, poll)

        def done(ok):
            self.pdf_btn.configure(text="PDF 저장")
            self.pdf_btn.state(["!disabled"])
            if ok:
                messagebox.showinfo(APP_TITLE, f"PDF로 저장했습니다.\n{pdf_path}")
                self._open_file(pdf_path)
                return
            # 실패 → 예전 방식: 브라우저 인쇄 창
            import webbrowser
            try:
                build_status_html([entry], html_print, stamp=stamp, auto_print=True)
                if not webbrowser.open(Path(html_print).as_uri()):
                    raise RuntimeError("브라우저를 열지 못했습니다.")
                messagebox.showwarning(APP_TITLE, "PDF 자동 저장에 실패해서 브라우저 인쇄 창으로 열었습니다.\n인쇄 창에서 프린터를 'PDF로 저장'으로 선택해 저장하세요.")
            except Exception as e:
                messagebox.showerror(APP_TITLE, f"PDF 저장에 실패했습니다.\n{e}\n\n파일: {html_print}")

        threading.Thread(target=work, daemon=True).start()
        self.after(150, poll)

    def on_field_edit(self, row_data: dict, col_key: str):
        schedule_id = row_data.get("schedule_id")
        if schedule_id is None:
            return
        entry = self.pending_edits.get(schedule_id)
        if entry is None:
            entry = {
                "schedule_id": schedule_id,
                "employee_id": row_data.get("employee_id"),
                "emp_no": row_data.get("emp_no"),
                "name": row_data.get("name"),
                "adjusted_is_next_day": row_data.get("adjusted_is_next_day", False),
                "overtime_minutes": row_data.get("overtime_minutes_raw"),
            }
            self.pending_edits[schedule_id] = entry
        entry["adj_start"] = row_data.get("adj_start", "-")
        entry["adj_end"] = row_data.get("adj_end", "-")
        entry["overtime_minutes"] = row_data.get("overtime_minutes_raw")
        entry["note"] = row_data.get("note_raw", "")
        self._update_pending_badge()

    def _update_pending_badge(self):
        n = len(self.pending_edits)
        if n > 0:
            self.save_btn.configure(text=f"변경사항 저장 ({n})")
            self.save_btn.state(["!disabled"])
        else:
            self.save_btn.configure(text="변경사항 저장")
            self.save_btn.state(["disabled"])

    def _guarded_load_report(self):
        if self._seat_edit_block():
            return
        if self.pending_edits:
            if not messagebox.askyesno(
                APP_TITLE,
                f"저장하지 않은 변경사항이 {len(self.pending_edits)}건 있습니다.\n"
                "조회하면 변경사항이 사라집니다. 계속하시겠습니까?",
            ):
                return
            self.pending_edits.clear()
            self._update_pending_badge()
        self.load_report()

    # ── 조회범위 즐겨찾기 (로그인 설정 json의 favorite_scopes) ──
    def _scope_labels(self):
        return [o["label"] for o in self.scope_options] or ["내 부서"]

    def _favorite_scopes(self):
        favs = load_local_config().get("favorite_scopes") or []
        labels = self._scope_labels()
        return [l for l in favs if l in labels]

    def _refresh_scope_combo(self):
        """즐겨찾기를 맨 위(★)로 올려 콤보 목록과 보이는 글자를 다시 만든다"""
        labels = self._scope_labels()
        favs = self._favorite_scopes()
        values = [f"★ {l}" for l in favs] + [l for l in labels if l not in favs]
        self.scope_combo.configure(values=values)
        cur = self.scope_var.get()
        self.scope_disp_var.set(f"★ {cur}" if cur in favs else cur)
        self.fav_btn.configure(text="★" if cur in favs else "☆")

    def _on_scope_combo(self):
        disp = self.scope_disp_var.get()
        self.scope_var.set(disp[2:] if disp.startswith("★ ") else disp)
        self._refresh_scope_combo()
        self._on_scope_selected()

    def _toggle_favorite_scope(self):
        cur = self.scope_var.get()
        favs = list(load_local_config().get("favorite_scopes") or [])
        if cur in favs:
            favs.remove(cur)
        else:
            favs.append(cur)
        save_local_config({"favorite_scopes": favs})
        self._refresh_scope_combo()
        cb = getattr(self, "on_fav_change", None)
        if cb:
            cb()

    def _on_scope_selected(self):
        if self._seat_edit_block():
            return
        self._guarded_load_report()
        if self.on_scope_change:
            self.on_scope_change(self._current_scope_option())

    def do_save_pending(self):
        if not self.pending_edits:
            return
        items = list(self.pending_edits.values())
        if not messagebox.askyesno(APP_TITLE, f"{len(items)}건의 변경사항을 저장하시겠습니까?"):
            return
        work_date = self.date_var.get()
        self.save_btn.state(["disabled"])

        def do_call():
            succeeded, failed = [], []
            for item in items:
                try:
                    if item.get("employee_id") is None or item.get("schedule_id") is None:
                        raise ApiError("employee_id/schedule_id 정보가 없어 저장할 수 없습니다.")
                    self.app.client.update_adjustment(
                        schedule_id=item["schedule_id"],
                        employee_id=item["employee_id"],
                        work_date=work_date,
                        start_time=hhmm_to_api(item.get("adj_start")),
                        end_time=hhmm_to_api(item.get("adj_end")),
                        overtime_minutes=item.get("overtime_minutes"),
                        adjusted_is_next_day=item.get("adjusted_is_next_day", False),
                        note=(item.get("note") or None),
                    )
                    succeeded.append(item)
                except Exception as e:
                    failed.append((item, str(e)))
            return succeeded, failed

        def on_done(result):
            succeeded, failed = result
            for item in succeeded:
                self.pending_edits.pop(item["schedule_id"], None)
            self._update_pending_badge()
            if failed:
                detail = "\n".join(
                    f"- {f[0].get('name', '')}({f[0].get('emp_no', '')}): {f[1]}" for f in failed[:10]
                )
                messagebox.showwarning(
                    APP_TITLE,
                    f"{len(succeeded)}건 저장 완료, {len(failed)}건 실패:\n{detail}",
                )
            else:
                messagebox.showinfo(APP_TITLE, f"{len(succeeded)}건 저장되었습니다.")
            self.load_report()

        def on_error(err):
            self.save_btn.state(["!disabled"])
            messagebox.showerror(APP_TITLE, f"저장 중 오류가 발생했습니다.\n{err}")

        self.app.run_async(do_call, on_done, on_error)

    def _current_scope_option(self) -> dict:
        label = self.scope_var.get()
        for opt in self.scope_options:
            if opt["label"] == label:
                return opt
        user = self.app.client.user
        return {
            "department_id": user.get("department_id"),
            "include_descendants": True,
        }

    def set_today(self):
        self.date_var.set(datetime.now().strftime("%Y-%m-%d"))
        self._guarded_load_report()

    def shift_date(self, delta):
        try:
            d = datetime.strptime(self.date_var.get(), "%Y-%m-%d")
        except ValueError:
            messagebox.showerror(APP_TITLE, "날짜 형식이 올바르지 않습니다 (YYYY-MM-DD).")
            return
        self.date_var.set((d + timedelta(days=delta)).strftime("%Y-%m-%d"))
        self._guarded_load_report()

    def load_report(self):
        if self._seat_edit_block():
            return
        try:
            datetime.strptime(self.date_var.get(), "%Y-%m-%d")
        except ValueError:
            messagebox.showerror(APP_TITLE, "날짜 형식이 올바르지 않습니다 (YYYY-MM-DD).")
            return

        opt = self._current_scope_option()
        work_date = self.date_var.get()
        self.info_var.set("조회 중...")

        def do_fetch():
            data = self.app.client.get_daily_report(
                work_date=work_date,
                department_id=opt["department_id"],
                include_descendants=opt.get("include_descendants", True),
            )
            ids = outsider_ids(data or {})  # 명단 밖에서 부서확인 누른 사람만 직급 조회
            data["_positions"] = self.app.client.positions_for(ids) if ids else {}
            return data

        def on_done(data):
            self.loaded_date = work_date
            self.loaded_dept_id = opt["department_id"]
            self.render(data)

        def on_error(err):
            self.info_var.set("조회된 데이터가 없습니다.")
            self.confirmation_history = []
            messagebox.showerror(APP_TITLE, f"조회에 실패했습니다.\n{err}")

        self.app.run_async(do_fetch, on_done, on_error)

    def render(self, data):
        groups = data.get("groups") or []
        rows = []
        for g in groups:
            group_label = g.get("label", "")
            bucket = classify_group_bucket(group_label)
            for r in g.get("rows") or []:
                rows.append(self._row_to_dict(r, group_label, bucket))
        self.raw_rows = rows
        self.last_data = data
        self.pending_edits.clear()
        self._update_pending_badge()

        confirmation = data.get("confirmation") or {}
        total = confirmation.get("total", len(rows))
        confirmed = confirmation.get("confirmed", 0)
        dept_name = data.get("department_name", "")
        done = bool(confirmation.get("is_completed"))
        self.confirmation_history = confirmation.get("history") or []

        self._info_text = f"{dept_name} · 대상 {total}명"
        self.info_var.set(self._info_text)
        self.confirm_btn.configure(text=f"부서 확인 ({confirmed}/{total})" if (not done and confirmed) else "부서 확인")

        self.apply_filter()
        if not self.highlight_emp_no:
            self.sheet.canvas.yview_moveto(0)

    def _row_to_dict(self, r, group_label, bucket):
        return report_row_to_dict(r, group_label, bucket)

    @staticmethod
    def _fmt_time(raw):
        return fmt_clock(raw)

    def apply_filter(self):
        self.sheet.set_report(self._sheet_entry(), self.highlight_emp_no)

    def do_department_confirm(self):
        if not self._can_confirm:
            messagebox.showwarning(APP_TITLE, "부서 확인 권한이 없습니다.")
            return
        if self.pending_edits:
            messagebox.showwarning(APP_TITLE, "저장하지 않은 변경사항이 있습니다. 먼저 '변경사항 저장'을 눌러주세요.")
            return
        miss = [r["name"] for r in self.raw_rows if needs_self_confirm(r)] \
            if self.loaded_date < datetime.now().strftime("%Y-%m-%d") else []
        if miss:
            shown = ", ".join(miss[:8]) + (f" 외 {len(miss) - 8}명" if len(miss) > 8 else "")
            if not messagebox.askyesno(APP_TITLE, f"본인확인이 안 된 사람이 {len(miss)}명 있습니다.\n({shown})\n\n그래도 진행하시겠습니까?"):
                return
        if not messagebox.askyesno(APP_TITLE, f"{self.date_var.get()} 일자 근태를 부서 확인 처리하시겠습니까?"):
            return
        opt = self._current_scope_option()
        work_date = self.date_var.get()
        self.confirm_btn.state(["disabled"])

        def do_call():
            return self.app.client.department_confirm(
                work_date, opt["department_id"], opt.get("include_descendants", True)
            )

        def on_done(_result):
            self.confirm_btn.state(["!disabled"])
            messagebox.showinfo(APP_TITLE, "부서 확인이 처리되었습니다.")
            self.load_report()

        def on_error(err):
            self.confirm_btn.state(["!disabled"])
            messagebox.showerror(APP_TITLE, f"부서 확인 처리에 실패했습니다.\n{err}")

        self.app.run_async(do_call, on_done, on_error)


# ──────────────────────────────────────────────────────────────────────────
# 마스터 목록 (v4.13) — 부서와 상관없이 이름·사번으로 검색해 담은 사람들을 한 표에서 보고 수정출퇴근·연장·내용을 입력
#  - 목록은 로그인한 사번별로 banwol_attendance_config.json 의 master_lists 에 저장 (같은 컴퓨터를 여러 명이 써도 각자 목록)
#  - 사람마다 "어느 조회범위에서 찾았는지"를 같이 저장해 두고, 조회할 때는 그 범위만 서버에서 불러와 골라 보여준다
#  - 부서확인·결재란은 없음 (부서 단위 기능이라서)
# ──────────────────────────────────────────────────────────────────────────
def master_user_key(user: dict) -> str:
    user = user or {}
    return str(user.get("emp_no") or user.get("id") or "")


def load_master_list(user: dict) -> list:
    lists = load_local_config().get("master_lists") or {}
    items = lists.get(master_user_key(user)) or []
    out = []
    for it in items:
        if isinstance(it, dict) and it.get("employee_id") is not None:
            out.append(it)
    return out


def save_master_list(user: dict, items: list):
    lists = dict(load_local_config().get("master_lists") or {})
    lists[master_user_key(user)] = items
    save_local_config({"master_lists": lists})


def _trim_blank_tail(ids: list) -> list:
    ids = list(ids)
    while ids and not ids[-1]:
        ids.pop()
    return ids


def load_master_layout(user: dict, items: list) -> tuple:
    """(왼쪽 칸 id 목록, 오른쪽 칸 id 목록) — 빈 줄은 "". 저장된 자리가 없으면 목록을 반으로 나눠 왼쪽 위부터 채운다.
    목록에서 빠진 사람은 자리에서 지우고, 자리에 없는 사람은 왼쪽 맨 아래에 붙인다."""
    ids = [str(it.get("employee_id")) for it in items]
    saved = (load_local_config().get("master_layouts") or {}).get(master_user_key(user))
    if isinstance(saved, dict):
        left = [str(i) if i else "" for i in saved.get("left", [])]
        right = [str(i) if i else "" for i in saved.get("right", [])]
    else:
        half = (len(ids) + 1) // 2
        left, right = ids[:half], ids[half:]
    have = set(ids)
    seen = set()

    def clean(col):
        out = []
        for i in col:
            if i and (i not in have or i in seen):
                i = ""
            if i:
                seen.add(i)
            out.append(i)
        return out
    left, right = clean(left), clean(right)
    for i in ids:
        if i not in seen:
            left.append(i)
            seen.add(i)
    return _trim_blank_tail(left), _trim_blank_tail(right)


def save_master_layout(user: dict, left: list, right: list):
    lays = dict(load_local_config().get("master_layouts") or {})
    lays[master_user_key(user)] = {"left": _trim_blank_tail(left), "right": _trim_blank_tail(right)}
    save_local_config({"master_layouts": lays})


def best_scope_for_group(group_label: str, options: list, fallback: dict) -> dict:
    """그룹 이름("반월 초지파트 A조") 앞부분과 가장 길게 겹치는 조회범위를 고른다. 못 찾으면 검색에 쓴 범위(fallback)"""
    g = (group_label or "").strip()
    best = None
    for o in options or []:
        name = str(o.get("label", "")).split(" (")[0].strip()
        if name and g.startswith(name) and (best is None or len(name) > len(best[0])):
            best = (name, o)
    return best[1] if best else fallback


def flatten_report_rows(data: dict) -> list:
    """[(그룹이름, 서버 행)]"""
    out = []
    for g in (data or {}).get("groups") or []:
        for r in g.get("rows") or []:
            out.append((g.get("label", ""), r))
    return out


def master_person_from_row(group_label: str, r: dict, options: list, search_opt: dict) -> dict:
    opt = best_scope_for_group(group_label, options, search_opt)
    return {
        "employee_id": r.get("employee_id"),
        "emp_no": str(r.get("emp_no", "")),
        "name": r.get("employee_name", ""),
        "position": r.get("employee_position", "") or "",
        "dept_name": str(opt.get("label", "")),
        "scope_id": str(opt.get("department_id")),
        "include_desc": bool(opt.get("include_descendants", True)),
    }


class MasterSheetPanel(StatusSheetPanel):
    """마스터 목록을 근태현황표(출력 양식) 모양 그대로 그린다 — 왼쪽 칸 / 오른쪽 칸에 사람을 자리대로 놓는다.
    칸 클릭 수정은 근태현황표와 같고, 이름 칸을 누르면 선택(파란 줄), '자리 편집'에서는 이름을 끌어서 자리를 옮긴다."""
    rows = ()
    sel_key = None
    _name_slots = ()
    left_ids = ()
    right_ids = ()
    pool_all = {}

    def __init__(self, parent, on_edit=None, can_edit_fn=None):
        super().__init__(parent, on_edit=on_edit, can_edit_fn=can_edit_fn, info_var=tk.StringVar())
        self.top_bar.pack_forget()  # 부서확인/경고 줄은 마스터에서 쓰지 않음

    # ── 데이터 ──
    def set_data(self, pool: dict, left: list, right: list, work_date: str = ""):
        """pool: {id문자열: 화면 행(dict)}, left/right: 칸별 id 목록(빈 줄은 "")"""
        self._close_editor()
        self.pool_all = dict(pool)
        self.left_ids, self.right_ids = list(left), list(right)
        self.rows = [pool[i] for i in self.left_ids + self.right_ids if i and i in pool]
        self.loaded_date = work_date or self.loaded_date
        self.entry = {"title": "마스터 목록", "date": self.loaded_date}
        if self.sel_key not in {str(r.get("employee_id")) for r in self.rows}:
            self.sel_key = None
        self._draw()

    def selected_row(self):
        for r in self.rows:
            if self.sel_key is not None and str(r.get("employee_id")) == self.sel_key:
                return r
        return None

    def select_emp(self, employee_id):
        self.sel_key = str(employee_id)
        self._draw()

    # ── 자리 편집 ──
    def begin_master_edit(self):
        if self.edit_mode:
            return
        self._close_editor()
        self.edit_mode = True
        self.work = {"L": list(self.left_ids), "R": list(self.right_ids)}
        self.pool = dict(self.pool_all)
        self._draw()

    def cancel_master_edit(self):
        self.edit_mode = False
        self.work, self.pool = None, {}
        self._draw()

    def commit_master_edit(self):
        left, right = _trim_blank_tail(self.work["L"]), _trim_blank_tail(self.work["R"])
        self.edit_mode = False
        self.work, self.pool = None, {}
        self.left_ids, self.right_ids = left, right
        self.rows = [self.pool_all[i] for i in left + right if i and i in self.pool_all]
        self._draw()
        return left, right

    def _rebuild_blocks(self):
        pass  # 끌어서 놓은 뒤 base가 부르는 함수 — 그리기는 self.work를 바로 쓰므로 할 일 없음

    # ── 그리기 ──
    def _draw_cell(self, key, row, rect):
        if key != "name":
            return super()._draw_cell(key, row, rect)
        c = self.canvas
        x1, y1, x2, y2 = rect
        cx = (x1 + x2) / 2
        dept = str(row.get("dept", "") or "").replace("반월 ", "")
        c.create_text(cx, y1 + (y2 - y1) * (0.38 if dept else 0.5), text=row.get("name", ""), font=self._f(12, True))
        if dept:
            c.create_text(cx, y1 + (y2 - y1) * 0.78, text=dept, font=self._f(8), fill="#6b7280", width=(x2 - x1) - 6)

    def _draw(self):
        c = self.canvas
        c.delete("all")
        self._cells, self._slots, self._late_rects, self._name_slots = [], [], [], []
        L, T = self._s(12), self._s(8)
        widths = [self._s(w) for w in self.BASE]
        H = sum(widths)
        ROW_H, BAR_H, HDR_H = self._s(46), self._s(26), self._s(24)
        c.create_text(L + H, T + self._s(30), text="마스터 목록 근태 현황", font=self._f(22, True))
        c.create_text(L + 4, T + self._s(72), text=date_title(self.loaded_date) if self.loaded_date else "",
                      font=self._f(12, True), anchor="w")
        y = T + self._s(92)
        if self.edit_mode:
            pool, ids2 = self.pool, (self.work["L"], self.work["R"])
        else:
            pool, ids2 = self.pool_all, (self.left_ids, self.right_ids)
        cols = [[pool.get(i) if i else None for i in ids] for ids in ids2]
        if not self.rows and not self.edit_mode:
            c.create_text(L + H, y + self._s(40), text="목록이 비어 있어요. '사람 추가'로 담아 주세요.",
                          font=self._f(11), fill="#6b7280")
            c.configure(scrollregion=(0, 0, 2 * H + 2 * L, y + self._s(90)))
            return
        per = max(len(cols[0]), len(cols[1]), 1) + (1 if self.edit_mode else 0)
        editable_ok = bool(self.can_edit_fn is None or self.can_edit_fn()) and not self._locked() and not self.edit_mode
        for half, blk in enumerate(("L", "R")):
            x0 = L + half * H
            chunk = cols[half]
            cnt = sum(1 for r in chunk if r is not None)
            c.create_rectangle(x0, y, x0 + H, y + BAR_H, fill="#d9d9d9", outline="#555")
            c.create_text(x0 + H / 2, y + BAR_H / 2, text=f"{cnt}명" if cnt else "", font=self._f(11, True))
            x = x0
            for wi, label in enumerate(self.LABELS):
                w = widths[wi]
                c.create_rectangle(x, y + BAR_H, x + w, y + BAR_H + HDR_H, fill="#ececec", outline="#888")
                c.create_text(x + w / 2, y + BAR_H + HDR_H / 2, text=label, font=self._f(10, True))
                x += w
            ry = y + BAR_H + HDR_H
            for k in range(per):
                row = chunk[k] if k < len(chunk) else None
                x = x0
                for wi, key in enumerate(self.KEYS):
                    w = widths[wi]
                    rect = (x, ry, x + w, ry + ROW_H)
                    pend = bool(row and key in row.get("_pcols", ()))
                    sel = bool(row and key == "name" and self.sel_key is not None
                               and str(row.get("employee_id")) == self.sel_key)
                    need = bool(row and key == "sign" and row.get("need_self"))
                    c.create_rectangle(*rect, fill="#fef9c3" if pend else ("#bfdbfe" if sel else ("#fee2e2" if need else "")),
                                       outline="#a3a3a3", width=1)
                    if row:
                        if key == "time" and row.get("bc_info"):
                            self._late_rects.append({"rect": rect, "text": row["bc_info"]})
                        self._draw_cell(key, row, rect)
                        if key == "name":
                            self._name_slots.append({"rect": rect, "row": row})
                        if key in ("time", "ot", "note") and editable_ok and row.get("schedule_id") is not None:
                            self._cells.append({"rect": rect, "kind": key, "row": row})
                    if key == "name" and self.edit_mode:
                        self._slots.append({"rect": rect, "block": blk, "idx": k, "row": row})
                    x += w
                ry += ROW_H
            c.create_rectangle(x0, y, x0 + H, ry, outline="#111", width=2)
        y = y + BAR_H + HDR_H + per * ROW_H + self._s(14)
        c.create_text(L + 4, y, text="* 빨간 글씨 비콘은 수정출퇴근 기준으로 확인이 필요한 것입니다 (마우스를 올리면 이유가 나옵니다).",
                      font=self._f(9), anchor="w")
        c.create_text(L + 2 * H - 2, y + self._s(8), text="신대양제지반월(주)", font=self._f(15, True), fill="#1f4e9e", anchor="e")
        c.configure(scrollregion=(0, 0, L * 2 + 2 * H, y + self._s(40)))

    def _on_press(self, event):
        if self.edit_mode:
            return super()._on_press(event)  # 끌기 시작 (base)
        cx, cy = self._xy(event)
        s = self._hit(self._name_slots, cx, cy)
        if s:
            self._press_serial = getattr(event, "serial", None)
            self.commit_editor()
            self.sel_key = str(s["row"].get("employee_id"))
            self._draw()
            return
        super()._on_press(event)


class MasterTab(tk.Frame):
    def __init__(self, parent, app: App):
        super().__init__(parent, bg=BG_APP)
        self.app = app
        self.items = load_master_list(app.client.user)
        self.left_ids, self.right_ids = load_master_layout(app.client.user, self.items)
        self.seat_editing = False
        self.pending_edits = {}
        self.rows_by_emp = {}   # employee_id → 화면 행(dict) (순서만 바꿀 때 다시 안 불러오려고 기억)
        self.loaded_date = ""
        self._loaded_once = False
        scope = app.client.scope or {}
        self.scope_options = scope.get("options") or []

        tk.Label(self, text="마스터 목록", font=("맑은 고딕", 11, "bold"),
                 bg=BG_APP, fg=TEXT_PRIMARY).pack(anchor="w", pady=(0, 6))

        card = tk.Frame(self, bg=BG_CARD, padx=12, pady=10, highlightbackground=BORDER_COLOR, highlightthickness=1)
        card.pack(fill="x", pady=(0, 6))
        self.toolbar_card = card
        self._tb_label = tk.Label(card, text="조회일자", bg=BG_CARD, fg=TEXT_SECONDARY,
                                  font=("맑은 고딕", 10, "bold"))
        self._tb_label.grid(row=0, column=0, sticky="w", padx=(0, 6))
        self.date_var = tk.StringVar(value=datetime.now().strftime("%Y-%m-%d"))
        self._tb_date = DatePickerField(card, self.date_var, width=11, on_change=self._guarded_load)
        self._tb_date.grid(row=0, column=1, sticky="w", padx=(0, 6))
        day_btns = tk.Frame(card, bg=BG_CARD)
        day_btns.grid(row=0, column=2, sticky="w", padx=(0, 6))
        ttk.Button(day_btns, text="전일", width=5, command=lambda: self.shift_date(-1)).pack(side="left")
        ttk.Button(day_btns, text="오늘", width=5, command=self.set_today).pack(side="left", padx=(3, 0))
        ttk.Button(day_btns, text="다음날", width=6, command=lambda: self.shift_date(1)).pack(side="left", padx=(3, 0))
        self._tb_go = ttk.Button(card, text="조회", width=6, command=self._guarded_load)
        self._tb_go.grid(row=0, column=3, sticky="w", padx=(0, 14))

        # 같은 줄: 사람 추가 / 순서 / 빼기 (왼쪽 조회 줄과 한 줄로 맞춤)
        mv = tk.Frame(card, bg=BG_CARD)
        mv.grid(row=0, column=4, sticky="w")
        self.add_btn = ttk.Button(mv, text="사람 추가", width=9, command=self.open_add_dialog)
        self.add_btn.pack(side="left", padx=(0, 10))
        self.seat_btn = ttk.Button(mv, text="자리 편집", width=9, command=self.toggle_seat_edit)
        self.seat_btn.pack(side="left", padx=(0, 3))
        self.seat_cancel_btn = ttk.Button(mv, text="취소", width=5, command=self.cancel_seat_edit)
        self.del_btn = ttk.Button(mv, text="빼기", width=5, command=self.remove_selected)
        self.del_btn.pack(side="left")
        card.columnconfigure(5, weight=1)
        self._tb_day = day_btns
        self._tb_mv = mv
        self._tb_wide = True
        card.bind("<Configure>", self._relayout_toolbar)

        # 안내 줄: 왼쪽 안내 문구 / 오른쪽 변경사항 저장 (툴바를 한 줄에 담으려고 저장 버튼을 여기로)
        info_row = tk.Frame(self, bg=BG_APP)
        info_row.pack(fill="x", pady=(0, 4))
        self.info_var = tk.StringVar(value="")
        tk.Label(info_row, textvariable=self.info_var, bg=BG_APP, fg=TEXT_SECONDARY,
                 font=("맑은 고딕", 9), anchor="w").pack(side="left", fill="x", expand=True)
        self.save_btn = ttk.Button(info_row, text="변경사항 저장", width=13, command=self.do_save_pending)
        if HAS_SV_TTK:
            self.save_btn.configure(style="Accent.TButton")
        self.save_btn.pack(side="right")
        self.save_btn.state(["disabled"])

        self.grid_panel = MasterSheetPanel(self, on_edit=self.on_field_edit,
                                           can_edit_fn=lambda: can_edit_adjustment(self.app.client.user))
        self.grid_panel.pack(fill="both", expand=True)
        self.winfo_toplevel().bind_all("<ButtonPress-1>", self._commit_on_press, add="+")
        self.save_btn.bind("<ButtonPress-1>", self._commit_on_press, add="+")
        self._update_empty_text()

    def _relayout_toolbar(self, event=None):
        """넓으면 한 줄(조회일자 … 사람 추가 · 순서 · 빼기 · 저장), 창이 좁아 안 들어가면 두 줄로"""
        try:
            need = sum(w.winfo_reqwidth() for w in (self._tb_label, self._tb_date, self._tb_day, self._tb_go,
                                                    self._tb_mv)) + 60
            wide = self.toolbar_card.winfo_width() >= need
        except tk.TclError:
            return
        if wide == self._tb_wide:
            return
        self._tb_wide = wide
        if wide:
            self._tb_mv.grid_configure(row=0, column=4, columnspan=1, pady=0)
        else:
            self._tb_mv.grid_configure(row=1, column=0, columnspan=4, pady=(8, 0))

    # ── 입력 중 다른 곳을 누르면 먼저 반영 ──
    def _commit_on_press(self, event):
        sh = self.grid_panel
        ed = getattr(sh, "_editor", None)
        if ed is None or event.widget is ed:
            return
        if getattr(sh, "_press_serial", None) == event.serial:
            return  # 방금 캔버스 클릭으로 새로 열린 입력창 → 닫지 않음
        try:
            if not sh.winfo_exists():
                return
        except tk.TclError:
            return
        sh.commit_editor()

    def _update_empty_text(self):
        if not self.items:
            self.info_var.set("목록이 비어 있어요. '사람 추가'로 이름이나 사번을 검색해서 담아 주세요.")

    # ── 날짜 ──
    def set_today(self):
        if self._seat_block():
            return
        self.date_var.set(datetime.now().strftime("%Y-%m-%d"))
        self._guarded_load()

    def shift_date(self, delta):
        if self._seat_block():
            return
        try:
            d = datetime.strptime(self.date_var.get(), "%Y-%m-%d")
        except ValueError:
            messagebox.showerror(APP_TITLE, "날짜 형식이 올바르지 않습니다 (YYYY-MM-DD).")
            return
        self.date_var.set((d + timedelta(days=delta)).strftime("%Y-%m-%d"))
        self._guarded_load()

    def _seat_block(self) -> bool:
        """자리 편집 중에는 조회·날짜 변경·사람 추가/빼기를 막는다"""
        if not self.seat_editing:
            return False
        messagebox.showinfo(APP_TITLE, "자리 편집 중입니다. '자리 확정'이나 '취소'를 먼저 눌러 주세요.")
        if self.loaded_date:
            self.date_var.set(self.loaded_date)
        return True

    # ── 자리 편집 ──
    def toggle_seat_edit(self):
        if not self.seat_editing:
            if self.pending_edits:
                messagebox.showinfo(APP_TITLE, "저장하지 않은 변경사항이 있어요. 먼저 '변경사항 저장'을 누르고 자리를 편집하세요.")
                return
            if not self.items:
                messagebox.showinfo(APP_TITLE, "목록이 비어 있어요. '사람 추가'로 먼저 담아 주세요.")
                return
            self.seat_editing = True
            self.grid_panel.begin_master_edit()
            self.seat_btn.configure(text="자리 확정")
            self.seat_cancel_btn.pack(side="left", padx=(0, 3), before=self.del_btn)
            self.info_var.set("자리 편집 중 — 이름을 끌어서 옮기세요 (끼워 넣기, Ctrl=교환). 끝나면 '자리 확정'")
        else:
            self.left_ids, self.right_ids = self.grid_panel.commit_master_edit()
            save_master_layout(self.app.client.user, self.left_ids, self.right_ids)
            self._end_seat_edit()

    def cancel_seat_edit(self):
        if not self.seat_editing:
            return
        self.grid_panel.cancel_master_edit()
        self._end_seat_edit()

    def _end_seat_edit(self):
        self.seat_editing = False
        self.seat_btn.configure(text="자리 편집")
        self.seat_cancel_btn.pack_forget()
        self._summary()

    def discard_ok(self, why: str) -> bool:
        if not self.pending_edits:
            return True
        if not messagebox.askyesno(
            APP_TITLE, f"저장하지 않은 변경사항이 {len(self.pending_edits)}건 있습니다.\n{why}하면 변경사항이 사라집니다. 계속하시겠습니까?"):
            return False
        self.pending_edits.clear()
        self._update_pending_badge()
        return True

    def _guarded_load(self):
        if self._seat_block():
            return
        if not self.discard_ok("조회"):
            if self.loaded_date:
                self.date_var.set(self.loaded_date)
            return
        self.load()

    # ── 조회 ──
    def load(self):
        try:
            datetime.strptime(self.date_var.get(), "%Y-%m-%d")
        except ValueError:
            messagebox.showerror(APP_TITLE, "날짜 형식이 올바르지 않습니다 (YYYY-MM-DD).")
            return
        self._loaded_once = True
        work_date = self.date_var.get()
        items = list(self.items)
        if not items:
            self.loaded_date = work_date
            self.rows_by_emp = {}
            self.grid_panel.set_data({}, [], [], work_date)
            self._update_empty_text()
            return
        self.info_var.set("조회 중...")

        def do_fetch():
            scopes = {}
            for it in items:
                scopes.setdefault((str(it.get("scope_id")), bool(it.get("include_desc", True))), []).append(it)
            found, errors = {}, {}
            for (sid, inc), _its in scopes.items():
                try:
                    data = self.app.client.get_daily_report(work_date=work_date, department_id=sid, include_descendants=inc)
                except Exception as e:
                    errors[(sid, inc)] = str(e)
                    continue
                for glabel, r in flatten_report_rows(data):
                    found.setdefault(str(r.get("employee_id")), (glabel, r))
            return found, errors

        def on_done(res):
            self.loaded_date = work_date
            self.pending_edits.clear()
            self._update_pending_badge()
            self._render(res[0], res[1], work_date)

        def on_error(err):
            self.info_var.set("조회에 실패했습니다.")
            messagebox.showerror(APP_TITLE, f"조회에 실패했습니다.\n{err}")

        self.app.run_async(do_fetch, on_done, on_error)

    def _render(self, found: dict, errors: dict, work_date: str):
        rows, real = [], []
        self.rows_by_emp = {}
        for it in self.items:
            eid = str(it.get("employee_id"))
            hit = found.get(eid)
            if hit:
                glabel, r = hit
                d = report_row_to_dict(r, glabel, classify_group_bucket(glabel))
                d["dept"] = it.get("dept_name") or glabel
                d["bc_msg"] = ""
                real.append(d)
            else:
                failed = (str(it.get("scope_id")), bool(it.get("include_desc", True))) in errors
                msg = "조회 실패(범위 오류)" if failed else "해당일 기록 없음"
                d = {"employee_id": it.get("employee_id"), "schedule_id": None, "emp_no": it.get("emp_no", ""),
                     "name": it.get("name", ""), "dept": it.get("dept_name", ""), "worked": "-", "check_in": "-",
                     "check_out": "-", "adj_start": "-", "adj_end": "-", "overtime": "-", "note": msg, "note_raw": msg,
                     "status": "", "dept_confirm": "-", "bc_msg": msg}
            self.rows_by_emp[eid] = d
            rows.append(d)
        mark_beacon_gaps(real, work_date)
        mark_missing_self(real, work_date)
        for d in real:
            d["bc_bad"] = bool(d.get("bc_in_bad") or d.get("bc_out_bad"))
            d["bc_msg"] = (d.get("bc_info") or "").replace("\n", " / ")
        self.grid_panel.set_data(self.rows_by_emp, self.left_ids, self.right_ids, work_date)
        bad = sum(1 for d in real if d.get("bc_bad"))
        txt = f"{len(rows)}명 · {work_date}"
        if bad:
            txt += f" · 확인 필요 {bad}명(빨간 글씨)"
        if errors:
            txt += f" · 조회 실패 범위 {len(errors)}개"
        self._summary_text = txt
        self.info_var.set(txt)

    def _summary(self):
        self.info_var.set(getattr(self, "_summary_text", "") or "")
        if not self.items:
            self._update_empty_text()

    def _redraw_from_cache(self, keep_emp=None):
        self.grid_panel.set_data(self.rows_by_emp, self.left_ids, self.right_ids, self.loaded_date)
        if keep_emp is not None:
            self.grid_panel.select_emp(keep_emp)

    # ── 목록 편집 ──
    def _save_items(self):
        save_master_list(self.app.client.user, self.items)
        save_master_layout(self.app.client.user, self.left_ids, self.right_ids)
        cb = getattr(self, "on_list_change", None)
        if cb:
            cb()

    def remove_selected(self):
        if self._seat_block():
            return
        row = self.grid_panel.selected_row()
        if not row:
            messagebox.showinfo(APP_TITLE, "뺄 사람을 표에서 먼저 눌러 주세요.")
            return
        eid = str(row.get("employee_id"))
        if not messagebox.askyesno(APP_TITLE, f"{row.get('name', '')}님을 목록에서 뺄까요?\n(근태 기록은 지워지지 않습니다)"):
            return
        self.items = [it for it in self.items if str(it.get("employee_id")) != eid]
        self.left_ids = _trim_blank_tail(["" if i == eid else i for i in self.left_ids])
        self.right_ids = _trim_blank_tail(["" if i == eid else i for i in self.right_ids])
        self.pending_edits.pop(row.get("schedule_id"), None)
        self._update_pending_badge()
        self.rows_by_emp.pop(eid, None)
        self._save_items()
        self._redraw_from_cache()
        self._update_empty_text()

    def add_people(self, people: list) -> int:
        have = {str(it.get("employee_id")) for it in self.items}
        n = 0
        for p in people:
            if str(p.get("employee_id")) in have:
                continue
            self.items.append(p)
            self.left_ids = list(self.left_ids) + [str(p.get("employee_id"))]  # 왼쪽 칸 맨 아래에 붙임
            have.add(str(p.get("employee_id")))
            n += 1
        if n:
            self._save_items()
        return n

    def open_add_dialog(self):
        if self._seat_block():
            return
        if not self.discard_ok("사람을 추가"):
            return
        MasterAddDialog(self, self.app, self.scope_options, self.date_var.get(), self._after_add)

    def _after_add(self):
        self.load()
        cb = getattr(self, "on_list_change", None)
        if cb:
            cb()

    # ── 수정 입력 / 저장 (근태현황표와 같은 방식) ──
    def on_field_edit(self, row_data: dict, col_key: str):
        schedule_id = row_data.get("schedule_id")
        if schedule_id is None:
            return
        entry = self.pending_edits.get(schedule_id)
        if entry is None:
            entry = {"schedule_id": schedule_id, "employee_id": row_data.get("employee_id"),
                     "emp_no": row_data.get("emp_no"), "name": row_data.get("name"),
                     "adjusted_is_next_day": row_data.get("adjusted_is_next_day", False),
                     "overtime_minutes": row_data.get("overtime_minutes_raw")}
            self.pending_edits[schedule_id] = entry
        entry["adj_start"] = row_data.get("adj_start", "-")
        entry["adj_end"] = row_data.get("adj_end", "-")
        entry["overtime_minutes"] = row_data.get("overtime_minutes_raw")
        entry["note"] = row_data.get("note_raw", "")
        self._update_pending_badge()

    def _update_pending_badge(self):
        n = len(self.pending_edits)
        if n > 0:
            self.save_btn.configure(text=f"변경사항 저장 ({n})")
            self.save_btn.state(["!disabled"])
        else:
            self.save_btn.configure(text="변경사항 저장")
            self.save_btn.state(["disabled"])

    def do_save_pending(self):
        if not self.pending_edits:
            return
        items = list(self.pending_edits.values())
        if not messagebox.askyesno(APP_TITLE, f"{len(items)}건의 변경사항을 저장하시겠습니까?"):
            return
        work_date = self.loaded_date or self.date_var.get()
        self.save_btn.state(["disabled"])

        def do_call():
            succeeded, failed = [], []
            for item in items:
                try:
                    if item.get("employee_id") is None or item.get("schedule_id") is None:
                        raise ApiError("employee_id/schedule_id 정보가 없어 저장할 수 없습니다.")
                    self.app.client.update_adjustment(
                        schedule_id=item["schedule_id"], employee_id=item["employee_id"], work_date=work_date,
                        start_time=hhmm_to_api(item.get("adj_start")), end_time=hhmm_to_api(item.get("adj_end")),
                        overtime_minutes=item.get("overtime_minutes"),
                        adjusted_is_next_day=item.get("adjusted_is_next_day", False),
                        note=(item.get("note") or None))
                    succeeded.append(item)
                except Exception as e:
                    failed.append((item, str(e)))
            return succeeded, failed

        def on_done(result):
            succeeded, failed = result
            for item in succeeded:
                self.pending_edits.pop(item["schedule_id"], None)
            self._update_pending_badge()
            if failed:
                detail = "\n".join(f"- {f[0].get('name', '')}({f[0].get('emp_no', '')}): {f[1]}" for f in failed[:10])
                messagebox.showwarning(APP_TITLE, f"{len(succeeded)}건 저장 완료, {len(failed)}건 실패:\n{detail}")
            else:
                messagebox.showinfo(APP_TITLE, f"{len(succeeded)}건 저장되었습니다.")
            self.load()

        def on_error(err):
            self.save_btn.state(["!disabled"])
            messagebox.showerror(APP_TITLE, f"저장 중 오류가 발생했습니다.\n{err}")

        self.app.run_async(do_call, on_done, on_error)


class MasterAddDialog(tk.Toplevel):
    """이름·사번으로 검색해서 마스터 목록에 사람을 담는 창 (조회범위 하나를 불러와 그 안에서 검색)"""

    def __init__(self, master_tab: "MasterTab", app: App, options: list, work_date: str, on_close):
        super().__init__(master_tab)
        self.title("사람 추가")
        self.configure(bg=BG_APP)
        self.mt, self.app, self.options, self.on_close_cb = master_tab, app, options, on_close
        self.work_date = work_date
        self.people = []      # [(group_label, 서버 행)]
        self.shown = {}       # tree iid → (group_label, 서버 행)
        self.added = 0
        self.geometry("620x520")
        self.transient(master_tab.winfo_toplevel())

        top = tk.Frame(self, bg=BG_APP, padx=10, pady=10)
        top.pack(fill="x")
        tk.Label(top, text="조회범위", bg=BG_APP, fg=TEXT_SECONDARY, font=("맑은 고딕", 10, "bold")).pack(side="left")
        labels = [o["label"] for o in options] or ["내 부서"]
        default = (app.client.scope or {}).get("default_label")
        self.scope_var = tk.StringVar(value=default if default in labels else labels[0])
        self.scope_combo = ttk.Combobox(top, textvariable=self.scope_var, values=labels, width=22, state="readonly")
        self.scope_combo.pack(side="left", padx=6)
        self.scope_combo.bind("<<ComboboxSelected>>", lambda e: self.fetch())
        ttk.Button(top, text="불러오기", command=self.fetch).pack(side="left")
        self.status_var = tk.StringVar(value="")
        tk.Label(top, textvariable=self.status_var, bg=BG_APP, fg=TEXT_SECONDARY, font=("맑은 고딕", 9)).pack(side="left", padx=8)

        srow = tk.Frame(self, bg=BG_APP, padx=10)
        srow.pack(fill="x")
        tk.Label(srow, text="검색", bg=BG_APP, fg=TEXT_SECONDARY, font=("맑은 고딕", 10, "bold")).pack(side="left")
        self.kw_var = tk.StringVar()
        self.kw_entry = ttk.Entry(srow, textvariable=self.kw_var, width=24)
        self.kw_entry.pack(side="left", padx=6)
        self.kw_var.trace_add("write", lambda *_: self.refilter())
        tk.Label(srow, text="이름 또는 사번", bg=BG_APP, fg=TEXT_MUTED, font=("맑은 고딕", 9)).pack(side="left")

        wrap = tk.Frame(self, bg=BG_APP, padx=10, pady=8)
        wrap.pack(fill="both", expand=True)
        cols = ("name", "emp_no", "position", "group", "state")
        self.tree = ttk.Treeview(wrap, columns=cols, show="headings", selectmode="extended", height=14)
        for c, t, w in (("name", "이름", 80), ("emp_no", "사번", 80), ("position", "직급", 70),
                        ("group", "소속(그룹)", 250), ("state", "", 70)):
            self.tree.heading(c, text=t)
            self.tree.column(c, width=w, anchor="center" if c != "group" else "w")
        sb = ttk.Scrollbar(wrap, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=sb.set)
        self.tree.pack(side="left", fill="both", expand=True)
        sb.pack(side="left", fill="y")
        self.tree.bind("<Double-1>", lambda e: self.add_selected())

        bot = tk.Frame(self, bg=BG_APP, padx=10, pady=8)
        bot.pack(fill="x")
        ttk.Button(bot, text="선택한 사람 추가", command=self.add_selected).pack(side="left")
        tk.Label(bot, text="(더블클릭도 됩니다 · 여러 명 선택 가능)", bg=BG_APP, fg=TEXT_MUTED,
                 font=("맑은 고딕", 9)).pack(side="left", padx=8)
        ttk.Button(bot, text="닫기", command=self.close).pack(side="right")
        self.protocol("WM_DELETE_WINDOW", self.close)
        self.kw_entry.focus_set()
        self.after(100, self.fetch)

    def _opt(self):
        label = self.scope_var.get()
        for o in self.options:
            if o["label"] == label:
                return o
        u = self.app.client.user
        return {"label": label, "department_id": u.get("department_id"), "include_descendants": True}

    def fetch(self):
        opt = self._opt()
        self.status_var.set("불러오는 중...")

        def do_fetch():
            return flatten_report_rows(self.app.client.get_daily_report(
                work_date=self.work_date, department_id=opt["department_id"],
                include_descendants=opt.get("include_descendants", True)))

        def on_done(rows):
            self.people = rows
            self.status_var.set(f"{len(rows)}명")
            self.refilter()

        def on_error(err):
            self.status_var.set("불러오기 실패")
            messagebox.showerror(APP_TITLE, f"불러오지 못했습니다.\n{err}", parent=self)

        self.app.run_async(do_fetch, on_done, on_error)

    def refilter(self):
        kw = self.kw_var.get().strip().lower()
        have = {str(it.get("employee_id")) for it in self.mt.items}
        self.tree.delete(*self.tree.get_children())
        self.shown = {}
        for glabel, r in self.people:
            name, emp = str(r.get("employee_name", "")), str(r.get("emp_no", ""))
            if kw and kw not in name.lower() and kw not in emp.lower():
                continue
            st = "✓ 담음" if str(r.get("employee_id")) in have else ""
            iid = self.tree.insert("", "end", values=(name, emp, r.get("employee_position", "") or "", glabel, st))
            self.shown[iid] = (glabel, r)

    def add_selected(self):
        sel = self.tree.selection()
        if not sel:
            return
        opt = self._opt()
        people = [master_person_from_row(self.shown[i][0], self.shown[i][1], self.options, opt) for i in sel if i in self.shown]
        n = self.mt.add_people(people)
        self.added += n
        self.status_var.set(f"{n}명 담았어요" if n else "이미 담겨 있어요")
        self.refilter()

    def close(self):
        added = self.added
        self.destroy()
        if added:
            self.on_close_cb()


class RequestTab(tk.Frame):
    COLUMNS = (
        ("no", "번호", 50),
        ("requested_at", "요청일", 138),
        ("emp_no", "사번", 76),
        ("name", "이름", 80),
        ("dept", "부서", 120),
        ("type", "유형", 110),
        ("work_date", "대상일", 96),
        ("content", "사유", 180),
        ("status", "상태", 60),
        ("processor", "처리자", 75),
    )
    HINT_TEXT = "※ 요청을 더블클릭하면 왼쪽 근태현황표에서 해당 날짜·인원으로 이동합니다."
    VIEW_INTEREST = "내 관심 목록"
    VIEW_CURRENT = "현재 조회범위만"
    STATUS_FILTERS = ("전체", "대기", "승인", "거절", "취소")
    TYPE_FILTERS = ("전체", "출퇴근 변경", "일정 등록/변경", "휴가 신청", "기타")

    def __init__(self, parent, app: App, on_pending_change=None, on_jump=None):
        super().__init__(parent, bg=BG_APP)
        self.app = app
        self.raw_rows = []
        self.on_pending_change = on_pending_change
        self.on_jump = on_jump
        self._can_act = can_approve_or_confirm(self.app.client.user)
        scope = app.client.scope or {}
        self.scope_options = scope.get("options") or []
        default_label = scope.get("default_label")
        self._fixed_scope = False
        if FIXED_DEPARTMENT_ID:
            fixed_opt = next((o for o in self.scope_options if o["department_id"] == str(FIXED_DEPARTMENT_ID)), None)
            if fixed_opt:
                self.scope_options = [fixed_opt]
                default_label = fixed_opt["label"]
                self._fixed_scope = True

        # 섹션 타이틀
        tk.Label(self, text="요청관리", font=("맑은 고딕", 11, "bold"),
                 bg=BG_APP, fg=TEXT_PRIMARY).pack(anchor="w", pady=(0, 6))

        # 상단 툴바 카드 (grid()로 왼쪽 기준선 완벽 정렬 & 부서 드롭다운 길이 고정)
        toolbar_card = tk.Frame(self, bg=BG_CARD, padx=12, pady=10,
                                highlightbackground=BORDER_COLOR, highlightthickness=1)
        toolbar_card.pack(fill="x", pady=(0, 6))

        today = datetime.now()
        # 기본값: 오늘이 속한 달의 1일 ~ 말일
        import calendar
        last_day = calendar.monthrange(today.year, today.month)[1]
        self.start_var = tk.StringVar(value=today.replace(day=1).strftime("%Y-%m-%d"))
        self.end_var = tk.StringVar(value=today.replace(day=last_day).strftime("%Y-%m-%d"))

        # Row 0: 시작일 | 날짜 | 종료일 | 날짜 | 부서(적정 폭 고정)
        tk.Label(toolbar_card, text="시작일", bg=BG_CARD, fg=TEXT_SECONDARY,
                 font=("맑은 고딕", 10, "bold"), width=5, anchor="w").grid(row=0, column=0, sticky="w", padx=(0, 4), pady=(0, 6))
        DatePickerField(toolbar_card, self.start_var, width=10).grid(row=0, column=1, sticky="w", padx=(0, 12), pady=(0, 6))

        tk.Label(toolbar_card, text="종료일", bg=BG_CARD, fg=TEXT_SECONDARY,
                 font=("맑은 고딕", 10, "bold"), width=5, anchor="w").grid(row=0, column=2, sticky="w", padx=(0, 4), pady=(0, 6))
        DatePickerField(toolbar_card, self.end_var, width=10).grid(row=0, column=3, sticky="w", padx=(0, 12), pady=(0, 6))

        labels = [o["label"] for o in self.scope_options] or ["내 부서"]
        self.scope_var = tk.StringVar(value=default_label if default_label in labels else labels[0])
        # 조회범위는 왼쪽 일일 근태보고서 쪽에서만 바꾸고(통일). 여기서는 "보기"만 고른다:
        #  - 내 관심 목록: 즐겨찾기한 조회범위 전체 + 마스터 목록에 담은 사람들의 요청 (둘 다 비면 현재 조회범위)
        #  - 현재 조회범위만: 왼쪽 근태현황표에서 고른 조회범위의 요청만
        self.view_var = tk.StringVar(value=self.VIEW_CURRENT if self._fixed_scope else self.VIEW_INTEREST)
        self.scope_info_var = tk.StringVar(value="")
        scope_display = tk.Frame(toolbar_card, bg=BG_CARD)
        scope_display.grid(row=0, column=4, columnspan=2, sticky="w", pady=(0, 6))
        tk.Label(scope_display, text="보기", bg=BG_CARD, fg=TEXT_SECONDARY,
                 font=("맑은 고딕", 10, "bold")).pack(side="left", padx=(0, 6))
        self.view_combo = ttk.Combobox(scope_display, textvariable=self.view_var, width=12, state="readonly",
                                       values=(self.VIEW_INTEREST, self.VIEW_CURRENT))
        self.view_combo.pack(side="left", padx=(0, 8))
        if self._fixed_scope:
            self.view_combo.state(["disabled"])
        self.view_combo.bind("<<ComboboxSelected>>", lambda e: self.load_requests())
        tk.Label(scope_display, textvariable=self.scope_info_var, bg=BG_CARD, fg=TEXT_PRIMARY,
                 font=("맑은 고딕", 9, "bold")).pack(side="left")

        # Row 1: 유형 | 콤보 | 상태 | 콤보 | 검색 | 입력 | 버튼
        tk.Label(toolbar_card, text="유형", bg=BG_CARD, fg=TEXT_SECONDARY,
                 font=("맑은 고딕", 10, "bold"), width=5, anchor="w").grid(row=1, column=0, sticky="w", padx=(0, 4))
        self.type_filter_var = tk.StringVar(value="전체")
        type_combo = ttk.Combobox(toolbar_card, textvariable=self.type_filter_var,
                                  values=self.TYPE_FILTERS, width=12, state="readonly")
        type_combo.grid(row=1, column=1, sticky="w", padx=(0, 12))
        type_combo.bind("<<ComboboxSelected>>", lambda e: self.apply_filter())

        tk.Label(toolbar_card, text="상태", bg=BG_CARD, fg=TEXT_SECONDARY,
                 font=("맑은 고딕", 10, "bold"), width=5, anchor="w").grid(row=1, column=2, sticky="w", padx=(0, 4))
        self.status_filter_var = tk.StringVar(value="대기")
        status_combo = ttk.Combobox(toolbar_card, textvariable=self.status_filter_var,
                                    values=self.STATUS_FILTERS, width=8, state="readonly")
        status_combo.grid(row=1, column=3, sticky="w", padx=(0, 12))
        status_combo.bind("<<ComboboxSelected>>", lambda e: self.apply_filter())

        search_wrap = tk.Frame(toolbar_card, bg=BG_CARD)
        search_wrap.grid(row=1, column=4, columnspan=2, sticky="w")
        tk.Label(search_wrap, text="검색", bg=BG_CARD, fg=TEXT_SECONDARY,
                 font=("맑은 고딕", 10, "bold")).pack(side="left", padx=(0, 6))
        self.keyword_var = tk.StringVar()
        ttk.Entry(search_wrap, textvariable=self.keyword_var, width=11).pack(side="left", padx=(0, 6))
        search_btn = ttk.Button(search_wrap, text="검색", command=self.load_requests)
        if HAS_SV_TTK:
            search_btn.configure(style="Accent.TButton")
        search_btn.pack(side="left")

        self.toolbar_card = toolbar_card
        self.hint_row = tk.Frame(self, bg=BG_APP)
        self.hint_row.pack(fill="x", pady=(0, 6))
        self.hint_var = tk.StringVar(value=self.HINT_TEXT)
        self.hint_lbl = tk.Label(self.hint_row, textvariable=self.hint_var,
                                 font=("맑은 고딕", 9), bg=BG_APP, fg=TEXT_MUTED, anchor="w")
        self.hint_lbl.pack(anchor="w")

        # 테이블 카드
        table_card = tk.Frame(self, bg=BG_CARD, highlightbackground=BORDER_COLOR, highlightthickness=1)
        table_card.pack(fill="both", expand=True, pady=(0, 8))

        self.tree = CardList(table_card)
        self.tree.grid(row=0, column=0, sticky="nsew")
        table_card.rowconfigure(0, weight=1)
        table_card.columnconfigure(0, weight=1)

        for status, color in REQUEST_STATUS_COLORS.items():
            self.tree.tag_configure(status, foreground=color)

        self.tree.bind("<<TreeviewSelect>>", self._on_selection_changed)
        self.tree.bind("<Double-1>", self._on_row_double_click)

        # 하단 액션 바
        action_bar = tk.Frame(self, bg=BG_CARD, padx=12, pady=8,
                              highlightbackground=BORDER_COLOR, highlightthickness=1)
        action_bar.pack(fill="x")
        self.selection_var = tk.StringVar(value="선택된 요청 없음")
        tk.Label(action_bar, textvariable=self.selection_var, font=("맑은 고딕", 10, "bold"),
                 bg=BG_CARD, fg=ACCENT_BLUE).pack(side="left")
        self.approve_btn = ttk.Button(action_bar, text="승인", command=self.do_approve)
        if HAS_SV_TTK:
            self.approve_btn.configure(style="Accent.TButton")
        self.approve_btn.pack(side="right", padx=(6, 0))
        self.reject_btn = ttk.Button(action_bar, text="거절", command=self.do_reject)
        self.reject_btn.pack(side="right")
        self.approve_btn.state(["disabled"])
        self.reject_btn.state(["disabled"])

        self.after(200, self.load_requests)

    def show_pending_only(self):
        """위쪽 '미승인 요청' 뱃지를 눌렀을 때: 유형 전체 + 상태 대기 + 검색어 비움 (기간·보기는 그대로)"""
        self.type_filter_var.set("전체")
        self.status_filter_var.set("대기")
        if self.keyword_var.get().strip():
            self.keyword_var.set("")
            self.load_requests()
        else:
            self.apply_filter()

    def _on_selection_changed(self, _event=None):
        sel = self.tree.selection()
        if not sel:
            self.selection_var.set("선택된 요청 없음")
            self.approve_btn.state(["disabled"])
            self.reject_btn.state(["disabled"])
            return
        row = next((r for r in self.raw_rows if str(r.get("id")) == sel[0]), None)
        if row:
            name = row.get("employee_name") or row.get("name", "-")
            self.selection_var.set(f"선택: {name} · {row.get('work_date', '-')}")
        is_pending = row is not None and self._status_label(row) == "대기"
        can_act = is_pending and self._can_act
        self.approve_btn.state(["!disabled"] if can_act else ["disabled"])
        self.reject_btn.state(["!disabled"] if can_act else ["disabled"])
        if is_pending and not self._can_act:
            self.selection_var.set(self.selection_var.get() + " (승인 권한 없음)")

    def _on_row_double_click(self, _event=None):
        sel = self.tree.selection()
        if not sel or not self.on_jump:
            return
        row = next((r for r in self.raw_rows if str(r.get("id")) == sel[0]), None)
        if not row:
            return
        work_date = row.get("work_date")
        emp_no = row.get("emp_no")
        if work_date:
            self.on_jump(work_date, emp_no, row.get("_src"))

    def _current_scope_option(self) -> dict:
        label = self.scope_var.get()
        for opt in self.scope_options:
            if opt["label"] == label:
                return opt
        user = self.app.client.user
        return {"department_id": user.get("department_id"), "include_descendants": True}

    def set_scope(self, option: dict):
        """왼쪽 일일 근태보고서에서 조회범위를 바꾸면 호출되어 같은 범위로 맞춘다."""
        if self._fixed_scope:
            return
        label = (option or {}).get("label")
        if label and label != self.scope_var.get():
            self.scope_var.set(label)
            if self._interest_mode():
                self._update_scope_info()  # 관심 목록은 현재 조회범위와 무관하니 다시 불러올 필요 없음
            else:
                self.load_requests()

    # ── 내 관심 목록(즐겨찾기 범위 + 마스터 목록 사람) ──
    def _interest_sources(self) -> list:
        """[{"opt": 조회범위, "all": 그 범위 요청 전부, "emps": 마스터 사람 사번들}] — 같은 범위는 한 번만 부른다"""
        if self._fixed_scope:
            return []
        by_label = {o["label"]: o for o in self.scope_options}
        srcs = {}

        def key_of(dept_id, inc):
            return (str(dept_id), bool(inc))

        for lab in load_local_config().get("favorite_scopes") or []:
            o = by_label.get(lab)
            if o:
                srcs.setdefault(key_of(o["department_id"], o.get("include_descendants", True)),
                                {"opt": o, "all": False, "emps": set()})["all"] = True
        for it in load_master_list(self.app.client.user):
            k = key_of(it.get("scope_id"), it.get("include_desc", True))
            o = next((x for x in self.scope_options
                      if key_of(x["department_id"], x.get("include_descendants", True)) == k), None)
            if o is None:
                o = {"label": it.get("dept_name", ""), "department_id": it.get("scope_id"),
                     "include_descendants": k[1]}
            d = srcs.setdefault(k, {"opt": o, "all": False, "emps": set()})
            if it.get("emp_no"):
                d["emps"].add(str(it["emp_no"]))
        return list(srcs.values())

    def _interest_mode(self) -> bool:
        return self.view_var.get() == self.VIEW_INTEREST and not self._fixed_scope and bool(self._interest_sources())

    def _update_scope_info(self):
        if self.view_var.get() == self.VIEW_INTEREST and not self._fixed_scope:
            srcs = self._interest_sources()
            if srcs:
                n_fav = sum(1 for x in srcs if x["all"])
                n_emp = len(load_master_list(self.app.client.user))
                parts = ([f"★ 범위 {n_fav}곳"] if n_fav else []) + ([f"마스터 {n_emp}명"] if n_emp else [])
                self.scope_info_var.set(" · ".join(parts))
                return
            self.scope_info_var.set(f"(관심 목록이 비어 있어 {self.scope_var.get()})")
            return
        self.scope_info_var.set(self.scope_var.get())

    def refresh_if_interest(self):
        """즐겨찾기나 마스터 목록이 바뀌었을 때 관심 목록 보기라면 다시 불러온다"""
        if self.view_var.get() == self.VIEW_INTEREST and not self._fixed_scope:
            self.load_requests()

    def load_requests(self):
        for v in (self.start_var.get(), self.end_var.get()):
            try:
                datetime.strptime(v, "%Y-%m-%d")
            except ValueError:
                messagebox.showerror(APP_TITLE, "날짜 형식이 올바르지 않습니다 (YYYY-MM-DD).")
                return

        self._update_scope_info()
        start, end, kw = self.start_var.get(), self.end_var.get(), self.keyword_var.get()
        sources = self._interest_sources() if self.view_var.get() == self.VIEW_INTEREST and not self._fixed_scope else []
        opt = self._current_scope_option()

        def do_fetch():
            if not sources:
                return self.app.client.get_requests(start, end, opt["department_id"],
                                                    opt.get("include_descendants", True), kw), []
            rows, seen, errors = [], set(), []
            for src in sources:
                o = src["opt"]
                try:
                    data = self.app.client.get_requests(start, end, o["department_id"],
                                                        o.get("include_descendants", True), kw)
                except Exception as e:
                    errors.append((o.get("label", ""), str(e)))
                    continue
                for r in data or []:
                    if not src["all"] and str(r.get("emp_no", "")) not in src["emps"]:
                        continue
                    rid = r.get("id")
                    if rid in seen:
                        continue
                    seen.add(rid)
                    r["_src"] = o
                    rows.append(r)
            if errors and len(errors) == len(sources):
                raise ApiError("관심 목록의 모든 범위 조회에 실패했습니다: " + "; ".join(f"{a}: {b}" for a, b in errors[:3]))
            rows.sort(key=lambda r: str(r.get("created_at") or r.get("requested_at") or ""), reverse=True)
            return rows, errors

        def on_done(res):
            data, errors = res
            if errors:
                self.hint_var.set(f"⚠ 조회 실패한 범위 {len(errors)}곳: " + ", ".join(a for a, _ in errors[:3]) + " (나머지만 표시)")
                self.hint_lbl.configure(fg="#b91c1c")
            else:
                self.hint_var.set(self.HINT_TEXT)
                self.hint_lbl.configure(fg=TEXT_MUTED)
            self.render(data)

        def on_error(err):
            messagebox.showerror(APP_TITLE, f"요청 목록 조회에 실패했습니다.\n{err}")

        self.app.run_async(do_fetch, on_done, on_error)

    def render(self, data):
        self.raw_rows = data or []
        if self.on_pending_change:
            pending_n = sum(1 for r in self.raw_rows if self._status_label(r) == "대기")
            self.on_pending_change(pending_n)
        self.apply_filter()

    def apply_filter(self):
        status_filter = self.status_filter_var.get()
        type_filter = self.type_filter_var.get()
        self.tree.delete(*self.tree.get_children())
        for idx, r in enumerate(self.raw_rows, start=1):
            status_label = self._status_label(r)
            if status_filter != "전체" and status_label != status_filter:
                continue
            type_label = format_request_type(r)
            if type_filter != "전체" and classify_request_type_bucket(type_label) != type_filter:
                continue
            raw_req_at = r.get("created_at") or r.get("requested_at")
            values = (
                idx,
                format_timestamp_kst(raw_req_at),
                r.get("emp_no", "-"),
                r.get("employee_name") or r.get("name", "-"),
                r.get("department_name") or r.get("department_path") or "-",
                type_label,
                r.get("work_date", "-"),
                r.get("reason") or r.get("content") or "-",
                status_label,
                r.get("processed_by_name") or "-",
            )
            self.tree.insert("", "end", iid=str(r.get("id")), values=values, tags=(status_label,))
        self._on_selection_changed()

    @staticmethod
    def _status_label(r):
        raw = (r.get("status") or r.get("state") or "").upper()
        if "APPROVE" in raw or "승인" in raw:
            return "승인"
        if "REJECT" in raw or "거절" in raw or "반려" in raw:
            return "거절"
        if "CANCEL" in raw or "취소" in raw:
            return "취소"
        return "대기"

    def _selected_request(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showwarning(APP_TITLE, "처리할 요청을 선택하세요.")
            return None
        req_id = sel[0]
        row = next((r for r in self.raw_rows if str(r.get("id")) == req_id), None)
        return req_id, row

    def do_approve(self):
        if not self._can_act:
            messagebox.showwarning(APP_TITLE, "승인 권한이 없습니다.")
            return
        selected = self._selected_request()
        if not selected:
            return
        req_id, row = selected
        if self._status_label(row) != "대기":
            messagebox.showinfo(APP_TITLE, "취소된 요청입니다." if self._status_label(row) == "취소" else "이미 처리된 요청입니다.")
            return
        if not messagebox.askyesno(APP_TITLE, "선택한 요청을 승인하시겠습니까?"):
            return

        work_date = row.get("work_date")

        def do_call():
            return self.app.client.approve_request(req_id, False, work_date)

        def on_done(result):
            warning = (result or {}).get("warning")
            if warning:
                messagebox.showwarning(APP_TITLE, warning)
            else:
                messagebox.showinfo(APP_TITLE, "승인 처리되었습니다.")
            self.load_requests()

        def on_error(err):
            messagebox.showerror(APP_TITLE, f"승인 처리에 실패했습니다.\n{err}")

        self.app.run_async(do_call, on_done, on_error)

    def do_reject(self):
        if not self._can_act:
            messagebox.showwarning(APP_TITLE, "거절 권한이 없습니다.")
            return
        selected = self._selected_request()
        if not selected:
            return
        req_id, row = selected
        if self._status_label(row) != "대기":
            messagebox.showinfo(APP_TITLE, "취소된 요청입니다." if self._status_label(row) == "취소" else "이미 처리된 요청입니다.")
            return

        reason = simpledialog.askstring(APP_TITLE, "거절 사유를 입력하세요:", parent=self)
        if reason is None:
            return  # 취소
        reason = reason.strip()
        if not reason:
            messagebox.showwarning(APP_TITLE, "거절 사유는 필수 입력입니다.")
            return

        def do_call():
            return self.app.client.reject_request(req_id, reason)

        def on_done(_result):
            messagebox.showinfo(APP_TITLE, "거절 처리되었습니다.")
            self.load_requests()

        def on_error(err):
            messagebox.showerror(
                APP_TITLE,
                "거절 처리에 실패했습니다. (거절 API는 아직 실제로 확인되지 않아 추정 주소로 호출합니다. "
                "F12로 '거절' 버튼 클릭 시 호출되는 요청을 캡처해주면 바로 고칠 수 있습니다)\n" + str(err),
            )

        self.app.run_async(do_call, on_done, on_error)


def main():
    app = App()
    app.mainloop()


if __name__ == "__main__":
    main()