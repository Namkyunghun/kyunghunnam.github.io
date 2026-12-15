# Kyunghun Nam 개인 연구 웹사이트

홈페이지의 연구 소개, FOAM, 프로필과 연락처를 유지하고 Notes에 영문 서베이 *Matrix-Aware Optimizers: A Survey*의 2026년 12월 15일 개정판을 반영했습니다. 웹 본문과 52쪽 PDF를 모두 제공합니다.

## GitHub Pages에 게시하기

1. 공개용 ZIP을 압축 해제합니다.
2. 기존 게시 폴더에 압축을 푼 파일과 하위 폴더를 복사합니다. 게시 폴더 바로 아래에 `index.html`, `.nojekyll`, `notes.html`, `notes/`, `assets/`가 있어야 합니다.
3. 기존 게시 브랜치에 변경 사항을 반영합니다. 사용자 지정 도메인을 사용한다면 기존 `CNAME` 파일을 보존합니다.
4. 게시 후 홈페이지와 Notes에서 각각 본문과 PDF를 열어 봅니다. 화면의 개정일과 BibTeX 파일도 확인합니다.

소스에 설정된 기본 주소는 `https://namkyunghun.github.io/kyunghunnam.github.io/`입니다. 웹사이트는 별도 빌드 없이 동작합니다. 이 파일 묶음은 저장소나 공개 사이트를 자동으로 바꾸지 않습니다.

## 전체 소스로 작업하기

전체 소스 ZIP에는 공개 웹사이트와 함께 관리 도구 및 테스트가 들어 있습니다. 아래 명령은 Python 3.10 이상에서 `index.html`이 있는 폴더를 기준으로 실행합니다.

```sh
python tools/serve.py
```

[홈페이지](http://127.0.0.1:8000/), [Notes](http://127.0.0.1:8000/notes.html), [서베이 전문](http://127.0.0.1:8000/notes/matrix-aware-optimizers.html)을 열 수 있습니다. Ctrl+C로 종료합니다.

| 수정 대상 | 파일 |
| --- | --- |
| 연구 소개, FOAM, 프로필, 서베이 소개 | `index.html` |
| Notes 목록 | `notes.html` |
| 웹 논문, 목차, 수식, 표, 부록, 참고문헌, 인용 정보 | `notes/matrix-aware-optimizers.html` |
| 개정 PDF, BibTeX, 그래프 | `assets/notes/matrix-aware-optimizers/` |
| 페이지 스타일과 기능 | `styles.css`, `notes.css`, `common.js` |
| 공개 파일 목록 | `tools/site_utils.py` |

웹 논문과 PDF는 독립적인 파일입니다. 다음 개정에서도 두 파일을 함께 갱신하고 홈페이지와 목록의 날짜·쪽수, 검색용 메타데이터, 본문과 다운로드용 BibTeX, 사이트맵을 맞춰 주세요. 두 개의 PNG는 기존 링크를 위해 보존하고 실제 본문에는 SVG를 사용합니다. 원고 작성일은 10월 8일, 웹 게시일은 10월 9일, 개정일은 12월 15일입니다.

## 검증하고 새 배포본 만들기

```sh
python tools/set_site_url.py --check
python -m unittest discover -s tests -p 'test_site*.py' -v
python tests/test_survey.py
python tools/package_site.py
```

마지막 명령은 공개 파일 30개가 들어 있는 `dist/site-publish.zip`을 생성합니다. 기존 `CNAME`이 있으면 그 파일도 포함됩니다. 개정 PDF를 교체할 때는 파일을 확인한 뒤 `tests/test_survey.py`의 SHA-256 값과 판본 관련 기준을 갱신합니다.

기본 주소가 달라질 때만 아래 예시 주소를 실제 게시 주소로 바꾸어 실행합니다. 이어서 위의 검증과 패키징을 다시 진행합니다.

```sh
python tools/set_site_url.py --url https://example.org/research/
```

이 명령은 사이트 내부의 절대 주소와 인용 정보를 수정합니다. DNS 및 GitHub Pages 설정은 별도로 관리합니다. 선택 사항인 브라우저 테스트의 실행법은 [영문 안내](README.md)에 있습니다. `AUDIT.md`와 `docs/validation/`은 9월 버전의 이전 작업 기록입니다.
