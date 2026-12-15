# SC-MouseUI (StarCraft EUD Mouse UI 라이브러리)
👉 **[MouseUI 웹 에디터 바로가기](https://ddussstar.github.io/textui/)**
스타크래프트 리마스터(EUD / epScript)에서 마우스 호버·클릭으로 동작하는 텍스트 UI를 **좌표 노가다 없이** 쉽게 만들기 위한 라이브러리 및 웹 비주얼 에디터 세트입니다.

## 주요 기능
- **비주얼 웹 에디터 (`index.html`)**: 브라우저에서 버튼 배치, 색상 설정, 히트박스 자동 계산 후 `ui_layout.json` 내보내기
- **Line 기반 Y좌표 자동 판정**: `DisplayAt` 줄 번호(0~10)만으로 위아래 좌표 자동 처리
- **좌/중/우 정렬 지원**: `ALIGN_LEFT`, `ALIGN_CENTER(\x13)`, `ALIGN_RIGHT(\x12)` 해상도별 자동 보정
- **게임 UI 편의 기능**: 클릭 시 색상 번쩍임, 조건부 비활성화(회색 표시 및 클릭 차단), 중복 클릭 방지(쿨타임), 호버/클릭/실패 효과음, 다중 페이지 전환(`PageManager`)
- **단일 파일 구조**: `MouseUI.eps` 하나에 마우스·화면 측정 기능 통합

---

## 파일 구성
```text
SC-MouseUI/
├── index.html          # 브라우저용 UI 비주얼 에디터
├── src/
│   ├── MouseUI.eps     # 핵심 라이브러리 (TriggerEditor 폴더에 복사)
│   └── uiLoader.py     # ui_layout.json 로더 (TriggerEditor 폴더에 복사)
└── example/
    ├── ui_layout.json  # 샘플 레이아웃
    ├── main.eps        # 초기화/루프 예시
    └── displayText.eps # 페이지 전환 예시
```

---

## 설치 및 필수 설정

### 1. 파일 복사
`src/MouseUI.eps`, `src/uiLoader.py`, 그리고 에디터에서 저장한 `ui_layout.json`을 맵의 `TriggerEditor` 폴더에 넣습니다.

### 2. MSQC 플러그인 필수 설정
EUD Editor의 MSQC 플러그인 설정 하단에 아래 4줄을 반드시 추가합니다.
```text
readMode.Exactly(1); MouseDown(L) : mouseClick, 1
readMode.Exactly(1); MouseDown(L); val, 0x6CDDC4 : mouseUserX
readMode.Exactly(1); MouseDown(L); val, 0x6CDDC8 : mouseUserY
readMode.Exactly(1); MouseDown(L); val, screenSizeX : screenUserX
```

### 3. 맵 환경 설정 확인 (`MouseUI.eps` 상단)
맵 크기와 로케이션 이름을 본인 맵에 맞게 확인합니다.
```eps
const MAP_HALF_SIZE  = 128 * 16;          // 64맵=1024, 128맵=2048, 256맵=4096
const checkscreenLoc = $L("checkScreen"); // 맵에 미리 만들어둔 로케이션 이름
const TEXT_BASE_Y    = 111;               // DisplayAt(0) 시작 Y 픽셀 (어긋나면 미세조정)
```

---

## 기본 사용법 (`main.eps`)

```eps
import MouseUI as ui;
import displayText as dt;

function onPluginStart() {
    randomize();
    ui.init(); // MSQC 변수 등록 (필수)

    foreach(cp : EUDLoopPlayer("Human")) {
        setcurpl(cp);
        dt.switchPage(cp, dt.PAGE_SHOP); // 초기 페이지 열기
    }
}

function beforeTriggerExec() {
    SetMemory(0x6509A0, SetTo, 0);
    ui.update(); // 프레임 카운터 + 마우스/해상도 갱신 (루프 바깥에 1회)
}

function afterTriggerExec() {
    foreach(cp : EUDLoopPlayer("Human")) {
        setcurpl(cp);
        dt.render(cp);
    }
}
```

---

## 비주얼 에디터 사용법
1. `index.html`을 브라우저에서 엽니다. (GitHub Pages 활성화 시: `https://ddussstar.github.io/textui/`)
2. 페이지와 줄(Line 0~10)을 선택해 텍스트, 동적 변수, 버튼을 배치합니다.
3. **`ui_layout.json 저장`**을 눌러 `TriggerEditor` 폴더에 덮어씁니다.
4. **`epScript 예시 복사`**로 생성된 코드를 `displayText.eps`에 붙여넣고 클릭 이벤트를 작성합니다.