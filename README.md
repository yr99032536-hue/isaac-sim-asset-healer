<h1 align="center">Isaac Sim Asset Healer</h1>
<p align="center"><strong>Codex 플러그인 · Isaac Sim 5.1 · Python · USD</strong></p>

평면도의 치수를 벽, 바닥, 출입구 좌표로 정리하고 Isaac Sim에서 실행할 Python 코드를 만듭니다. 문을 가로막는 벽이나 중복된 충돌체를 장면 생성 전에 검토할 수 있습니다.

![출입구를 중심으로 벽을 두 구간으로 나눈 평면도와 Script Editor 및 SimulationApp용 코드 생성 흐름](docs/figures/overview.svg)

## 어떤 결과물을 받을 수 있나요?

| 작업 환경 | 요청할 결과 | 실행 방법 |
|---|---|---|
| Isaac Sim GUI를 이미 열어 둔 경우 | [Script Editor 코드](templates/script_editor_scene_template.py) | 편집기에 생성한 코드를 붙여 넣고 실행 |
| 같은 장면을 반복해서 생성할 경우 | [독립 실행 스크립트](templates/standalone_simulation_app_template.py) | Isaac Sim Python으로 `SimulationApp` 시작 |

플러그인이 생성한 코드를 사용자가 로컬에서 실행합니다. MCP의 `execute_script` 연결이 없어도 두 방식을 사용할 수 있습니다.

## 예시 요청

> 가로 8m, 세로 5m인 방을 가운데 벽으로 나누고, 벽 중앙에 폭 1.2m 출입구를 남겨 줘. 원점은 방의 중심으로 잡고 벽 높이는 2.7m로 해 줘. 모서리·벽·출입구·바닥 좌표표와 Script Editor 코드를 작성해 줘.

[평면도 처리 절차](workflows/floorplan-to-script-editor.md)에 따라 치수와 원점을 먼저 확인합니다. 벽은 출입구 양쪽으로 나누고, 바닥이 끊기거나 장애물의 충돌 영역이 통로를 막지 않는지 검사합니다. 창문이나 가구를 추가할 때는 사용할 수 있는 에셋 경로를 먼저 확인합니다.

두 템플릿에는 위 예시의 바닥과 외벽 4개, 가운데 출입구 양쪽 벽이 들어 있습니다. 다른 평면도에 사용할 때는 예시 데이터 표를 교체하세요. 출입구 폭이 0 이하이거나 개구부가 벽 끝을 벗어나면 해당 벽을 만들기 전에 오류를 표시합니다.

## 독립 실행

Codex에서 [플러그인 설정](.codex-plugin/plugin.json)을 등록하거나 [생성 지침](skills/isaac-sim-asset-healer/SKILL.md)을 참조합니다. 생성한 Python 파일을 `generated_scene.py`로 저장한 뒤 Isaac Sim 환경에서 실행하세요.

```bash
"${ISAAC_PYTHON:-python}" generated_scene.py
```

`ISAAC_PYTHON`을 지정하지 않으면 현재 환경의 `python`을 사용합니다. 별도 설치본은 Python 실행 파일이나 `python.sh`의 절대 경로를 지정하세요.

## 기존 장면에 적용하기 전

- [생성 규칙](rules/isaac-sim-asset-healer-rules.md)에서 좌표 단위와 충돌체 처리 기준을 확인합니다.
- 코드를 다시 실행하면 생성 대상 루트 프림과 그 아래의 오브젝트가 정리될 수 있습니다. 기존 작업과 경로가 겹치지 않는지 확인합니다.
- 독립 실행 코드는 `SimulationApp`을 시작한 뒤 Isaac Sim 모듈을 불러옵니다. 생성하는 Python 소스에는 ASCII 문자를 사용합니다.
