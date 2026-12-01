# AI 에이전트 활용 원칙과 방법론

AI를 이용한 작업·탐구·학습에서 참고할 개인적인 원칙과 방법을 정리한다. 특정 모델이나 서비스의 사용법보다 오래 유지할 수 있는 기준에 집중한다.

## 문서

- [원칙](PRINCIPLES.md): 무엇을 지향하고 어떤 판단 기준을 유지하는가
- [방법론](METHODS.md): 목적과 상황에 따라 어떤 접근법을 선택하는가
- [구현](IMPLEMENTATION.md): 이를 실천하도록 환경을 구성하는 일반적인 방식
- [프로필](profiles/): 환경별로 상시 적용할 수 있는 선택적인 행동 지침
- [스킬](skills/): 방법론을 필요할 때 활용할 수 있도록 구성한 독립적인 수행 지침

원칙은 판단 기준, 방법론은 실천 방식, 구현은 이를 가능하게 하는 수단이다. 프로필과 스킬은 이를 환경에서 활용하는 선택적 지침이며, 각각 상시 행동 기준과 필요한 방법의 구체적인 수행을 지원한다. 이러한 구분은 독립적인 시스템이나 필수 절차를 뜻하지 않는다.

## 사용과 관리

원칙을 상황에 맞게 함께 고려하고, 목적 달성에 필요한 방법과 실현 수단을 선택한다. 모든 문서를 매번 에이전트에 전달하거나 모든 방법을 강제하지 않는다. 스킬은 사용자가 요청하거나 에이전트가 작업 목적에 적합하다고 판단할 때 선택할 수 있으며, 스킬을 사용하지 않아도 기존 문서와 독립형 프로필을 활용할 수 있다.

문서와 스킬에는 일반적으로 재사용할 내용을 남기고, 특정 프로젝트의 이력·도구 설치법·실험 기록은 포함하지 않는다. 의미 있는 기준이나 수행 지침이 달라질 때만 수정하며 Git 이력으로 변경을 추적한다. 환경별 지침과 스킬은 원칙과 방법론의 원본을 대신하지 않는다.

이 문서는 개인의 활용 기준이지 모든 사용자에게 적용되는 표준을 주장하지 않는다.

## Codex 플러그인

[Agent Principles](plugin.json)는 이 저장소의 모든 [스킬](skills/)을 함께 설치할 수 있는 Skills-only 플러그인이다. [Agent Plugins 명세](https://agent-plugins.org/)의 루트 매니페스트를 사용하며, 스킬의 원본은 기존 `skills/`에 유지한다. 별도의 MCP 서버, 훅, 설치 스크립트는 포함하지 않는다.

### 설치

플러그인 및 Marketplace를 지원하는 Codex CLI에서 다음 명령으로 [Marketplace](.agents/plugins/marketplace.json)를 등록한다.

```sh
codex plugin marketplace add minjungw00/agent-principle-project --ref main
codex plugin marketplace list
```

등록은 플러그인 설치와 구별된다. ChatGPT 데스크톱 앱을 재시작한 뒤 Codex의 Plugins Directory에서 `Agent Principles` Marketplace를 선택하고 `agent-principles`를 설치한다. 새 세션에서 필요한 스킬을 직접 요청하거나 에이전트가 상황에 따라 선택하도록 한다. 실제 탐색 및 설치 기능은 클라이언트와 버전에 따라 달라질 수 있다.

[스킬 활용형 AGENTS 프로필](profiles/AGENTS.with-skills.md)은 선택적으로 사용할 수 있다. 플러그인 설치만으로 상시 지침에 적용되지는 않는다. 기존 지침이 있다면 덮어쓰지 말고 필요한 내용을 통합한다. [프로필 사용 및 설계 기준](profiles/README.md)을 참고한다.

### 업데이트 및 관리

```sh
codex plugin marketplace upgrade agent-principles-marketplace
```

Marketplace를 갱신한 뒤 Plugins Directory에서 설치된 플러그인의 업데이트 상태를 확인한다. 필요한 경우 설치본을 갱신하고 새 세션에서 사용한다. GitHub의 변경이 캐시된 설치본에 즉시 반영된다고 가정하지 않는다.

현재 배포 원본은 `main` 브랜치이며 고정된 릴리스를 보장하지 않는다. 스킬이나 플러그인 구성의 의미 있는 배포 변경 시 `plugin.json`의 버전을 갱신한다. 필요해지면 태그나 특정 커밋으로 배포 원본을 고정할 수 있다.

플러그인 구조와 클라이언트별 사용 방법은 [OpenAI 공식 패키징 문서](https://developers.openai.com/plugins/build/plugins)를 참고한다. GitHub Marketplace를 통한 제공은 OpenAI 공식 Plugins Directory에 제출하거나 등록하는 것과는 별개다.

## 라이선스

이 저장소의 문서와 지침은 [MIT 라이선스](LICENSE)에 따라 제공한다.
