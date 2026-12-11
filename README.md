# 배우다스피치 데일리 훈련 (시제품)

몸 · 마음 · 말 — 매일 5분 말하기 훈련 웹앱. 파일 하나(`index.html`)로 동작해요.

## 자동 배포
`main` 브랜치에 올리면 GitHub Actions가 GitHub Pages로 자동 배포해요.
처음 한 번만: 저장소 **Settings → Pages → Source를 "GitHub Actions"** 로 바꿔 주세요.

배포 주소: `https://<계정>.github.io/<저장소 이름>/`

## 기록
- 기록은 각 사용자 폰(브라우저)에만 저장돼요. 서버 없음.
- 기획 결정: `docs-plan.md`


---

# 배우다스피치 홈페이지 (`home/`)

주소: https://givercany.github.io/baeuda-speech/home/

## 바로 수정하고 배포하는 법 (휴대폰·PC 모두 가능)
1. GitHub에서 `home/index.html` 파일을 엽니다.
2. 오른쪽 위 연필 아이콘(Edit)을 누릅니다.
3. 글자를 고칩니다. 찾기: PC는 Ctrl+F, 휴대폰은 브라우저의 '페이지에서 찾기'.
4. **Commit changes**를 누릅니다.
5. 1~2분 뒤 홈페이지에 반영됩니다. 상단 **Actions** 탭에 초록 체크가 뜨면 배포가 끝난 것입니다.

글자만 고칠 때는 `<`와 `>` 사이(태그)는 건드리지 말고, 그 바깥 글자만 바꾸세요.

## 사진 바꾸기
`home/img/` 폴더에 같은 이름으로 새 사진을 올리면 그대로 바뀝니다(Add file → Upload files).

## 폴더 구성
| 경로 | 내용 |
|---|---|
| `home/index.html` | 실제 홈페이지(이 파일 = 최종본) |
| `home/img/` | 사진·영상 |
| `home/sitemap.xml` | 네이버·구글 검색용 페이지 목록 |
| `source/home-canvas/` | Claude 디자인 캔버스 원본(백업) |
| `tools/build_home.py` | 캔버스 원본 → `home/index.html` 변환 스크립트 |

## 주의
- `home/index.html`이 최종본입니다. GitHub에서 직접 고친 내용이 있으면, Claude에게 "GitHub 최신본 기준으로 고쳐 줘"라고 알려 주세요. 캔버스 원본으로 다시 만들 때 직접 고친 내용이 덮이지 않게 합니다.
- 저장소 루트 `index.html`은 데일리 훈련 앱입니다. 홈페이지와 다른 파일이에요.
